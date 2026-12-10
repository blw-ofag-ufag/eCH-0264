"""
Passages (eCH-0264:Passage) from Fedlex.

Reads the Akoma Ntoso XML of a consolidated version of a federal act from Fedlex
and creates one node per structural unit (article, paragraph, letter, annex,
number) with its wording and a generated citation in German, French and Italian.
Which acts and which parts of them are included is defined in SOURCES.

Usage: python fedlex_passages.py --output build/rdf/00-integrated.ttl
"""
import argparse
import re
import urllib.parse
import urllib.request
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, XSD

ECH = Namespace("https://agriculture.ld.admin.ch/eCH-0264/1/")
SCHEMA = Namespace("http://schema.org/")
PASSAGE_ROOT = "https://agriculture.ld.admin.ch/inspections/passage/"
SPARQL = "https://fedlex.data.admin.ch/sparqlendpoint"
AKN = "{http://docs.oasis-open.org/legaldocml/ns/akn/3.0}"
LANGS = ("de", "fr", "it")

# Act (ELI without date), version (date), abbreviation per language, included parts (eId prefixes)
SOURCES = [
    {
        "work": "https://fedlex.data.admin.ch/eli/cc/2013/765",
        "version": "20261124",
        "abbr": {"de": "DZV", "fr": "OPD", "it": "OPD"},
        # subtrees to include (eId prefixes); ancestors of included units are added automatically
        "include": [
            "art_71_f", "art_71_g", "annex_5",                      # grassland-based milk and meat production (GMF)
            "art_72", "art_73", "art_75",                           # animal welfare contributions, RAUS
            "annex_6/lvl_u1/lvl_B/lvl_1", "annex_6/lvl_u1/lvl_B/lvl_2",
        ],
    },
]

LABELS = {  # citation label of each structural level per language
    "art":   {"de": "Art. {}",    "fr": "art. {}",   "it": "art. {}"},
    "para":  {"de": "Abs. {}",    "fr": "al. {}",    "it": "cpv. {}"},
    "let":   {"de": "Bst. {}",    "fr": "let. {}",   "it": "lett. {}"},
    "annex": {"de": "Anhang {}",  "fr": "annexe {}", "it": "allegato {}"},
    "num":   {"de": "Ziff. {}",   "fr": "ch. {}",    "it": "n. {}"},
}
SEPARATOR = {"de": " ", "fr": ", ", "it": " "}


def manifestation_url(work, version, lang):
    """URL of the XML file of a version, via jolux:isExemplifiedBy."""
    query = f"""PREFIX jolux: <http://data.legilux.public.lu/resource/ontology/jolux#>
SELECT ?f WHERE {{ <{work}/{version}/{lang}/xml> jolux:isExemplifiedBy ?f }}"""
    request = urllib.request.Request(SPARQL, urllib.parse.urlencode({"query": query}).encode(),
                                     {"Accept": "text/csv"})
    rows = urllib.request.urlopen(request, timeout=60).read().decode().splitlines()[1:]
    if not rows:
        raise RuntimeError(f"No XML manifestation for {work}/{version}/{lang}")
    return rows[0].strip('"')


def text_of(element):
    """Wording of an element without number, heading, footnotes and nested structural units."""
    return _text(element)


def _text(element):
    parts = []

    def walk(node, top):
        if node.tag == AKN + "authorialNote" or (not top and node.tag in (AKN + "num", AKN + "heading")):
            return
        if not top and node.get("eId") and node.tag != AKN + "listIntroduction":
            return
        if node.text:
            parts.append(node.text)
        for child in node:
            walk(child, False)
            if child.tail:
                parts.append(child.tail)

    walk(element, True)
    return re.sub(r"\s+", " ", "".join(parts)).strip()


def segments(eid):
    """Splits an eId into structural levels: [(level, number), ...]."""
    out = []
    for part in eid.split("/"):
        if part.startswith("art_"):
            out.append(("art", re.sub(r"_([a-z]+)$", r"\1", part[4:])))
        elif part.startswith("annex_"):
            out.append(("annex", re.sub(r"_([a-z]+)$", r"\1", part[6:])))
        elif part == "para":
            continue                                   # sole paragraph of an article
        elif part.startswith("para_"):
            out.append(("para", part[5:]))
        elif re.fullmatch(r"lbl_[a-z]+", part):
            out.append(("let", part[4:]))
        elif re.fullmatch(r"lvl_[A-Z]", part):
            out.append(("let", part[4:]))                      # annex letter, e.g. Anhang 6 Bst. B
        elif part.startswith("list_"):
            continue                                           # list container without own number
        elif part.startswith(("lvl_", "lbl_")) and part != "lvl_u1":
            number = part[4:].replace("_", ".")
            if out and out[-1][0] == "num":
                out.pop()                              # «Ziff. 1» and «Ziff. 1.1» -> only «Ziff. 1.1»
            out.append(("num", number))
    return out


def citation(eid, abbr, lang):
    return SEPARATOR[lang].join(LABELS[level][lang].format(n) for level, n in segments(eid)) + " " + abbr[lang]


def canonical(eid):
    """Maps the eId of the annex body to the annex: annex_5/lvl_u1/x -> annex_5/x."""
    return re.sub(r"/list_[^/]+", "", eid.replace("/lvl_u1", ""))


def passage_iri(work, version, eid):
    eid = re.sub(r"/list_[^/]+", "", eid)
    return URIRef(PASSAGE_ROOT + str(uuid.uuid5(uuid.NAMESPACE_URL, f"{work}/{version}#{canonical(eid)}")))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    graph = Graph()
    output = Path(args.output)
    if output.exists() and output.stat().st_size:
        graph.parse(output, format="turtle")          # keep the output of earlier pipeline scripts

    for source in SOURCES:
        work, version, abbr = source["work"], source["version"], source["abbr"]
        consolidation = URIRef(f"{work}/{version}")
        trees = {lang: ET.fromstring(urllib.request.urlopen(manifestation_url(work, version, lang), timeout=120).read())
                 for lang in LANGS}
        position = 0
        last_numbered = {}                             # parent key -> key of its last numbered item
        seen_keys = set()
        for element in trees["de"].iter():
            eid = element.get("eId")
            if not eid or element.tag == AKN + "listIntroduction":
                continue
            if not any(eid == p or eid.startswith(p + "/") or p.startswith(eid + "/") for p in source["include"]):
                continue                               # neither inside nor an ancestor of an included subtree
            if eid.rsplit("/", 1)[-1].startswith("list_"):
                continue                               # list container: its items are attached to the parent
            key = canonical(eid)
            if key.endswith("/para") and "/" not in key[:-5]:
                continue                               # sole paragraph: its text belongs to the article
            key = re.sub(r"^(art_[^/]+)/para/", r"\1/", key)   # children of a sole paragraph belong to the article
            parent, _, last = key.rpartition("/")
            if re.fullmatch(r"lbl_[a-z]", last) and parent in last_numbered and re.search(r"/lvl_\d+$", parent):
                # Fedlex puts some letters of a numbered item into a separate list; attach them to that item
                key = last_numbered[parent] + "/" + last
            elif re.fullmatch(r"lbl_\d+(_\d+)*", last):
                last_numbered[parent] = key
            node = passage_iri(work, version, key)
            position += 1
            parent_key = re.sub(r"/list_[^/]+", "", key).rsplit("/", 1)[0] if "/" in key else None
            number = re.fullmatch(r"lbl_(\d+(?:_\d+)+)", last)
            if number:
                # Fedlex lists «1.1.1» as a sibling of «1.1»; make it a sub-passage of «1.1» if that exists
                upper = f"{parent}/lbl_{number.group(1).rsplit('_', 1)[0]}"
                if upper in seen_keys:
                    parent_key = upper
            seen_keys.add(key)
            graph.add((node, RDF.type, ECH.Passage))
            graph.add((node, SCHEMA.identifier, Literal(key)))
            graph.add((node, SCHEMA.position, Literal(position, datatype=XSD.integer)))
            graph.add((node, SCHEMA.isPartOf, passage_iri(work, version, parent_key) if parent_key else consolidation))
            is_heading_level = element.tag == AKN + "level" and element.find(AKN + "heading") is not None
            for lang in LANGS:
                graph.add((node, SCHEMA.name, Literal(citation(key, abbr, lang), lang=lang)))
                found = trees[lang].find(f".//*[@eId='{eid}']")
                if found is None:
                    continue
                heading = found.find(AKN + "heading")
                if heading is not None and text_of(heading):
                    graph.add((node, SCHEMA.headline, Literal(text_of(heading), lang=lang)))
                text = text_of(found)
                if element.tag == AKN + "article":
                    single = found.find(f"{AKN}paragraph[@eId='{eid}/para']")
                    text = " ".join(t for t in [text, text_of(single) if single is not None else ""] if t)
                if text and not is_heading_level:          # headed levels only carry a headline
                    graph.add((node, SCHEMA.text, Literal(text, lang=lang)))

    graph.serialize(output, format="turtle")
    print(f"Wrote {len(graph)} triples to {output}")


if __name__ == "__main__":
    main()
