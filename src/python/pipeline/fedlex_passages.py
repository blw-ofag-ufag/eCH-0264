"""
Passages (eCH-0264:Passage) from Fedlex.

Reads the Akoma Ntoso XML of every consolidated version of a federal act listed
in src/rdf/data/documents.ttl (schema:Legislation) and creates one node per
structural unit (title, chapter, section, article, paragraph, letter, annex,
number) with its wording and a generated citation in German, French and Italian.
Every version is represented completely. Downloaded XML files are cached in
build/cache/fedlex.

Usage: python fedlex_passages.py --output build/rdf/00-integrated.ttl
"""
import argparse
import json
import re
import sys
import urllib.parse
import urllib.request
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, XSD

ECH = Namespace("https://agriculture.ld.admin.ch/eCH-0264/1/")
SCHEMA = Namespace("http://schema.org/")
JOLUX = "http://data.legilux.public.lu/resource/ontology/jolux#"
PASSAGE_ROOT = "https://agriculture.ld.admin.ch/inspections/passage/"
SPARQL = "https://fedlex.data.admin.ch/sparqlendpoint"
AKN = "{http://docs.oasis-open.org/legaldocml/ns/akn/3.0}"
LANGS = ("de", "fr", "it")
DOCUMENTS = Path("src/rdf/data/documents.ttl")
CACHE = Path("build/cache/fedlex")

# eIds that belong to the normative text (not to the preface or the metadata)
CONTENT = re.compile(r"^(art_|annex_|tit_|chap_|sec_|disp_|part_|lvl_[IVX]+(_|/|$))")

LABELS = {  # citation label of each structural level per language
    "art":   {"de": "Art. {}",    "fr": "art. {}",   "it": "art. {}"},
    "para":  {"de": "Abs. {}",    "fr": "al. {}",    "it": "cpv. {}"},
    "let":   {"de": "Bst. {}",    "fr": "let. {}",   "it": "lett. {}"},
    "annex": {"de": "Anhang {}",  "fr": "annexe {}", "it": "allegato {}"},
    "num":   {"de": "Ziff. {}",   "fr": "ch. {}",    "it": "n. {}"},
    "table": {"de": "Tab. {}",    "fr": "tabl. {}",  "it": "tab. {}"},
}
ANNEX_UNNUMBERED = {"de": "Anhang", "fr": "annexe", "it": "allegato"}
SEPARATOR = {"de": " ", "fr": ", ", "it": " "}


# ------------------------------------------------------------------ Fedlex access
def sparql(query):
    request = urllib.request.Request(SPARQL, urllib.parse.urlencode({"query": query}).encode(),
                                     {"Accept": "text/csv"})
    rows = urllib.request.urlopen(request, timeout=120).read().decode().splitlines()[1:]
    return [[c.strip('"') for c in re.findall(r'"[^"]*"|[^,]+', row)] for row in rows]


# The endpoint needs several seconds per query, so lookups are batched (one query for all acts) and
# cached: XML files by version (immutable), short titles in a JSON file keyed by work.
def xml_path(version, lang):
    return CACHE / (version.split("/eli/cc/")[1].replace("/", "_") + f"_{lang}.xml")


def fetch_xml(versions):
    """Downloads the XML files of all versions and languages that are not cached yet. One SPARQL query
    finds their URLs (jolux:isExemplifiedBy)."""
    missing = [(v, lang) for v in versions for lang in LANGS if not xml_path(v, lang).exists()]
    if not missing:
        return
    values = " ".join(f"<{v}/{lang}/xml>" for v, lang in missing)
    rows = sparql(f"PREFIX jolux: <{JOLUX}> SELECT ?m ?f WHERE {{ VALUES ?m {{ {values} }} ?m jolux:isExemplifiedBy ?f }}")
    urls = {m: f for m, f in rows}
    CACHE.mkdir(parents=True, exist_ok=True)
    for v, lang in missing:
        url = urls.get(f"{v}/{lang}/xml")
        if url:
            xml_path(v, lang).write_bytes(urllib.request.urlopen(url, timeout=180).read())


def short_titles(works):
    """Abbreviation of each act per language (jolux:titleShort), e.g. DZV / OPD / OPD: {work: {lang: title}}."""
    path = CACHE / "short_titles.json"
    cached = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    missing = [w for w in works if w not in cached]
    if missing:
        values = " ".join(f"<{w}>" for w in missing)
        rows = sparql(f"""PREFIX jolux: <{JOLUX}>
SELECT ?w ?lang ?t WHERE {{ VALUES ?w {{ {values} }} ?w jolux:isRealizedBy ?e . ?e jolux:titleShort ?t ; jolux:language ?l .
  BIND(LCASE(REPLACE(STR(?l), "^.*/", "")) AS ?lang) }}""")
        codes = {"deu": "de", "fra": "fr", "ita": "it"}
        for w in missing:
            cached[w] = {}
        for w, lang, title in rows:
            if title:
                cached[w][codes.get(lang, lang)] = title
        CACHE.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(cached, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    return {w: cached[w] for w in works}


def load_xml(version, lang):
    path = xml_path(version, lang)
    return ET.parse(path).getroot() if path.exists() else None


# ------------------------------------------------------------------ text
def text_of(element):
    """Wording of an element without number, heading, footnotes and nested structural units.
    Bullet items stay part of the text; tables are rendered row by row («cell | cell»)."""
    parts = []

    def walk(node, top):
        tag, eid = node.tag, node.get("eId") or ""
        bullet = eid.rsplit("/", 1)[-1].startswith("bull_")
        if tag == AKN + "authorialNote" or (not top and tag in (AKN + "num", AKN + "heading")):
            return
        if not top and eid and tag != AKN + "listIntroduction" and not bullet:
            return
        if tag == AKN + "table":
            parts.append("\n" + table_text(node) + "\n")
            return
        if tag == AKN + "br":
            parts.append("\n")                       # line break inside a paragraph or heading
            return
        if bullet:
            parts.append("\n– ")
        elif tag == AKN + "p" and parts:
            parts.append("\n")                       # paragraphs without own eId (e.g. «1 … 2 …» in annexes)
        if node.text:
            parts.append(node.text)
        for child in node:
            walk(child, False)
            if child.tail:
                parts.append(child.tail)

    walk(element, True)
    text = re.sub(r"[ \t\r\f\v]+", " ", "".join(parts))
    text = re.sub(r" *\n *", "\n", text)
    return re.sub(r"\n{2,}", "\n", text).strip()


def cell_text(cell):
    """Text of a table cell without footnotes; paragraphs, list items and line breaks separated by « / »."""
    parts = []

    def walk(node, parent=None):
        if node.tag == AKN + "authorialNote":
            return
        first_in_item = parent is not None and parent.tag == AKN + "item" and node.tag == AKN + "p"
        if node.tag in (AKN + "p", AKN + "item", AKN + "br") and parts and not first_in_item:
            parts.append(" / ")
        if node.text:
            parts.append(node.text)
        for child in node:
            walk(child, node)
            if child.tail:
                parts.append(child.tail)

    walk(cell)
    text = re.sub(r"\s+", " ", "".join(parts))
    return re.sub(r"(\s*/\s*)+", " / ", text).strip(" /")


def table_text(table):
    """A table row by row: «cell | cell»."""
    rows = []
    for row in table.iter(AKN + "tr"):
        cells = [cell_text(cell) for cell in row]
        rows.append(" | ".join(c for c in cells if c))
    return "\n".join(r for r in rows if r)


def num_text(element):
    num = element.find(AKN + "num")
    return re.sub(r"\s+", " ", "".join(num.itertext())).strip().rstrip(":").strip() if num is not None else ""


# ------------------------------------------------------------------ keys and citations
def joined(tokens, dotted):
    """eId tokens as a number: 71 f -> 71f, 24 a bis -> 24abis, 39 40 -> 39–40, c d -> c–d; dotted: 1 1 1 -> 1.1.1."""
    groups, current = [], ""
    for token in tokens:
        if dotted and token.isdigit() and current:
            current += "." + token
        elif not dotted and current and (
                (token.isdigit() and re.search(r"\d", current)) or
                (len(token) == 1 and token.isalpha() and current[-1].isalpha())):
            groups.append(current)
            current = token
        else:
            current += token
    groups.append(current)
    return "–".join(g for g in groups if g)


def is_container(part, first):
    """Titles, chapters, sections, transitional provisions and Roman top-level divisions."""
    return part.split("_")[0] in ("tit", "chap", "sec", "disp") or (first and re.fullmatch(r"lvl_[IVX]+(_[a-z]+)?", part))


def segments(key, numbers=None, paras=None):
    """Splits a key into citable levels: [(level, number), ...]. Containers are left out.

    numbers maps keys of numbered levels to the number printed in the XML (e.g. «3.1a»);
    the eId alone is ambiguous (lbl_31_a may be «3.1a» or «31a»). paras maps keys of list items to the
    paragraph number printed in the list introduction (annex paragraphs without own eId)."""
    out, parts = [], key.split("/")
    for i, part in enumerate(parts):
        tokens = part.split("_")
        head = tokens[0]
        if is_container(part, i == 0) or part == "para" or re.fullmatch(r"(lvl|list|bull)_u\d+", part):
            continue
        if head == "art":
            out.append(("art", joined(tokens[1:], False)))
        elif head == "annex":
            out.append(("annex", "" if tokens[1].startswith("u") else joined(tokens[1:], False)))
        elif head == "para":
            out.append(("para", joined(tokens[1:], False)))
        elif head == "tab":
            out.append(("table", tokens[1]))
        elif head == "part" or re.fullmatch(r"(lvl|lbl)_[A-Z]+", part):
            out.append(("let", tokens[1]))
        elif head == "lbl" and tokens[1].isalpha():
            para = (paras or {}).get("/".join(parts[:i + 1]))
            if para and not any(level == "para" for level, _ in out):
                out.append(("para", para))             # «Ziff. 2.1 Abs. 2 Bst. a»
            out.append(("let", joined(tokens[1:], False)))
        elif head in ("lvl", "lbl"):
            number = (numbers or {}).get("/".join(parts[:i + 1])) or joined(tokens[1:], True)
            if out and out[-1][0] == "num" and re.match(re.escape(out[-1][1]) + r"(\.?\d|[a-z])", number):
                out.pop()                              # «Ziff. 1» and «Ziff. 1.1» or «Ziff. 11» -> only the latter
            out.append(("num", number))                # relative numbers stay: «Ziff. 13 Ziff. 1»
    return out


def printed_number(element):
    """Number of a numbered level as printed, e.g. «3.1a» or «6.1a.1»; None if it is no plain number."""
    num = num_text(element).rstrip(".").strip() if element is not None else ""
    return num if re.fullmatch(r"\d+[a-z]*(\.\d+[a-z]*)*", num) else None


def citation(key, abbr, lang, numbers=None, paras=None):
    """Citation, e.g. «Art. 71g Abs. 1 Bst. a DZV»."""
    labels = [ANNEX_UNNUMBERED[lang] if level == "annex" and not n else LABELS[level][lang].format(n)
              for level, n in segments(key, numbers, paras)]
    return SEPARATOR[lang].join(labels) + " " + abbr[lang] if labels else ""


def table_blocks(tree):
    """Keys of the blocks of table annexes: {(component, block): "annex_2/tab_5" or "annex_2/tab_5/blk_2"}.

    Fedlex publishes the tables of a numbered annex as unnumbered annex components (eId annex_u1/…),
    each with one or more blocks (lvl_u1, lvl_u2). The blocks of a component form one table, except
    a last block whose heading equals the heading of the next component: Fedlex sometimes appends
    the notes of a table to the preceding component, so this block starts the next table."""
    order, annex, component = [], None, 0
    for element in tree.iter():
        eid = element.get("eId") or ""
        if re.match(r"annex_\d+(/|$)", eid):
            annex = eid.split("/")[0]
        match = re.fullmatch(r"annex_u\d+/(lvl_u\d+)", eid)
        if match and annex:
            component += match.group(1) == "lvl_u1"
            heading = element.find(AKN + "heading")
            order.append((annex, component, match.group(1), " ".join(text_of(heading).split()) if heading is not None else ""))
    keys, count, part, forward = {}, {}, 0, False
    for i, (annex, component, block, heading) in enumerate(order):
        nxt = order[i + 1] if i + 1 < len(order) else None
        if block == "lvl_u1" and not forward:
            count[annex] = count.get(annex, 0) + 1
            part = 1
        elif block != "lvl_u1" and nxt and nxt[2] == "lvl_u1" and nxt[0] == annex and heading and heading == nxt[3]:
            count[annex] = count.get(annex, 0) + 1     # notes that belong to the next table
            part, forward = 1, True
            keys[(component, block)] = f"{annex}/tab_{count[annex]}"
            continue
        else:
            part += 1
        forward = False
        keys[(component, block)] = f"{annex}/tab_{count[annex]}" + (f"/blk_{part}" if part > 1 else "")
    return keys


def canonical(eid):
    """Key of a structural unit: annex body and list containers removed, e.g. annex_5/lvl_u1/x -> annex_5/x."""
    return re.sub(r"/(list|bull)_u\d+(?=/)", "", eid.replace("/lvl_u1", ""))


def passage_iri(version, key):
    return URIRef(PASSAGE_ROOT + str(uuid.uuid5(uuid.NAMESPACE_URL, f"{version}#{key}")))


# ------------------------------------------------------------------ one version
def add_version(graph, version, abbr):
    trees = {lang: load_xml(version, lang) for lang in LANGS}
    if trees["de"] is None:
        print(f"  no XML for {version}, skipped", file=sys.stderr)
        return 0
    index = {}                                         # lang -> eId -> elements (eIds repeat in table annexes)
    for lang, tree in trees.items():
        if tree is not None:
            index[lang] = {}
            for e in tree.iter():
                if e.get("eId"):
                    index[lang].setdefault(e.get("eId"), []).append(e)
    occurrence = {}                                    # eId -> number of times seen in the German tree
    paras, list_para = {}, {}                          # item key -> paragraph number; item element -> number
    for block in trees["de"].iter(AKN + "blockList"):
        intro = block.find(AKN + "listIntroduction")
        sup = intro.find(AKN + "sup") if intro is not None else None
        if sup is not None and not (intro.text or "").strip() and (sup.text or "").strip().isdigit():
            for item in block.findall(AKN + "item"):
                list_para[item] = sup.text.strip()
    annex = None                                       # last numbered annex
    blocks, component = table_blocks(trees["de"]), 0  # table blocks: (component, block) -> key
    parent_of = {child: parent for parent in trees["de"].iter() for child in parent}
    key_of, keys, last_numbered, position = {}, set(), {}, 0
    numbers = {}                                       # key -> number as printed in the XML
    tables = {lang: list(tree.iter(AKN + "table")) for lang, tree in trees.items() if tree is not None}
    table_no, previous = -1, None                      # (node, element) of the passage created last
    texts = {}                                         # node -> lang -> text

    def inside(element, ancestor):
        while element is not None:
            if element is ancestor:
                return True
            element = parent_of.get(element)
        return False

    for element in trees["de"].iter():
        if element.tag == AKN + "table":
            table_no += 1
            # tables outside the passage element (Fedlex places them after a list) or in a container belong to the preceding passage
            if previous is not None and (not inside(element, previous[1]) or previous[0] not in texts):
                for lang, found in tables.items():
                    if table_no < len(found):
                        old = texts.setdefault(previous[0], {}).get(lang, "")
                        texts[previous[0]][lang] = (old + "\n" + table_text(found[table_no])).strip()
            continue
        eid = element.get("eId")
        if not eid or not CONTENT.match(eid) or element.tag == AKN + "listIntroduction":
            continue
        if eid.rsplit("/", 1)[-1].startswith(("list_", "bull_")):
            continue                                   # list containers and bullets belong to the parent
        if element.tag == AKN + "paragraph" and eid.endswith("/para"):
            continue                                   # sole paragraph: its text belongs to the article
        occurrence[eid] = occurrence.get(eid, 0) + 1
        if re.match(r"annex_\d", eid):
            annex = eid.split("/")[0]
        key = re.sub(r"^(art_[^/]+)/para/", r"\1/", canonical(eid))
        head, _, rest = key.partition("/")
        if head.startswith("annex_u") and annex:
            # Fedlex publishes the tables of a numbered annex as separate unnumbered annexes,
            # all with the eId annex_u1/…; see table_blocks()
            match = re.match(r"lvl_u\d+", rest)
            block = match.group(0) if match else "lvl_u1"
            sub = rest[len(block):].lstrip("/") if match else rest
            if block == "lvl_u1" and not sub:
                component += 1
            key = blocks.get((component, block), f"{annex}/tab_0") + (f"/{sub}" if sub else "")
        upper, _, last = key.rpartition("/")
        if re.fullmatch(r"lbl_[a-z]", last) and upper in last_numbered and re.search(r"/lvl_\d+$", upper):
            key = last_numbered[upper] + "/" + last    # letters that Fedlex put into a separate list
        elif re.fullmatch(r"lbl_\d+(_\d+)*", last):
            last_numbered[upper] = key
        if key in keys and re.fullmatch(r"lbl_[a-z]+", last) and upper in last_numbered \
                and f"{last_numbered[upper]}/{last}" not in keys:
            key = f"{last_numbered[upper]}/{last}"     # letters of a later list belong to the last numbered item
        if key in keys:
            key = eid                                  # collision after simplification: keep the full eId
            if key in keys:
                continue
        keys.add(key)
        key_of[element] = key
        if element in list_para:
            paras[key] = list_para[element]
        if re.fullmatch(r"(lvl|lbl)_\d+(_[0-9a-z]+)*", key.rsplit("/", 1)[-1]) and printed_number(element):
            numbers[key] = printed_number(element)

        # parent: nearest ancestor in the XML that is a passage; numbered siblings «1.1.1» go below «1.1»
        ancestor, parent = parent_of.get(element), None
        while ancestor is not None and parent is None:
            parent, ancestor = key_of.get(ancestor), parent_of.get(ancestor)
        number = re.fullmatch(r"lbl_(\d+(?:_\d+)+)", key.rsplit("/", 1)[-1])
        if number:
            sibling = f"{key.rsplit('/', 1)[0]}/lbl_{number.group(1).rsplit('_', 1)[0]}"
            if sibling in keys and sibling != key:
                parent = sibling
        if parent is None and annex and key.startswith(annex + "/tab_") and annex in keys:
            parent = annex                             # table annexes belong to their numbered annex

        node = passage_iri(version, key)
        previous = (node, element)
        position += 1
        graph.add((node, RDF.type, ECH.Passage))
        graph.add((node, SCHEMA.identifier, Literal(key)))
        graph.add((node, SCHEMA.position, Literal(position, datatype=XSD.integer)))
        graph.add((node, SCHEMA.isPartOf, passage_iri(version, parent) if parent else URIRef(version)))
        last_part = key.rsplit("/", 1)[-1]
        container = is_container(last_part, "/" not in key) or last_part.startswith("part_") and not segments(key)
        for lang in LANGS:
            same = index.get(lang, {}).get(eid, [])
            found = same[occurrence[eid] - 1] if len(same) >= occurrence[eid] else None
            if container:
                num = num_text(found) if found is not None else ""
                if not num and found is not None and found.find(AKN + "heading") is not None:
                    num = " ".join(text_of(found.find(AKN + "heading")).split())   # e.g. transitional provisions without number
                label = f"{num} {abbr[lang]}" if num else ""
            else:
                label = citation(key, abbr, lang, numbers, paras)
            if label:
                graph.add((node, SCHEMA.name, Literal(label, lang=lang)))
            if found is None:
                continue
            heading = found.find(AKN + "heading")
            headline = " ".join(text_of(heading).split()) if heading is not None else ""
            if headline:                               # line breaks in headings become spaces
                graph.add((node, SCHEMA.headline, Literal(headline, lang=lang)))
            if container:
                continue                               # titles, chapters and sections only carry a headline
            text = text_of(found)                      # headed levels: own text below the heading, if any
            if found.tag == AKN + "article":
                single = found.find(f"{AKN}paragraph[@eId='{eid}/para']")
                text = "\n".join(t for t in [text, text_of(single) if single is not None else ""] if t)
            if text:
                texts.setdefault(node, {})[lang] = text
    for node, by_lang in texts.items():
        for lang, text in by_lang.items():
            graph.add((node, SCHEMA.text, Literal(text, lang=lang)))
    return position


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    graph = Graph()
    output = Path(args.output)
    if output.exists() and output.stat().st_size:
        graph.parse(output, format="turtle")          # keep the output of earlier pipeline scripts

    documents = Graph().parse(DOCUMENTS, format="turtle")
    versions = sorted(str(s) for s in documents.subjects(RDF.type, SCHEMA.Legislation)
                      if re.search(r"/eli/cc/.+/\d{8}$", str(s)))
    fetch_xml(versions)
    all_titles = short_titles(sorted({v.rsplit("/", 1)[0] for v in versions}))
    abbreviations = {}
    for version in versions:
        work = version.rsplit("/", 1)[0]
        if work not in abbreviations:
            titles = all_titles[work]
            own = str(documents.value(URIRef(version), SCHEMA.alternateName) or "")
            sr = str(documents.value(URIRef(version), SCHEMA.legislationIdentifier) or "")
            fallback = titles.get("de") or own or f"SR {sr}"
            abbreviations[work] = {lang: titles.get(lang) or fallback for lang in LANGS}
        print(f"  {version}: {add_version(graph, version, abbreviations[work])} passages")

    graph.serialize(output, format="turtle")
    print(f"Wrote {len(graph)} triples to {output}")


if __name__ == "__main__":
    main()
