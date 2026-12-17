"""
Passages (eCH-0264:Passage) from PDF documents of private organisations.

Reads every schema:DigitalDocument in src/rdf/data/documents.ttl whose schema:url
is a PDF and that has a normative character (see NOT_NORMATIVE), extracts the text
and splits it into passages along the numbering of the document («2.4», «2.4.1»,
letters «a.»/«a)», parts «Teil II»). Each passage gets its number, heading, wording,
citation, first page and a link to that page of the PDF. Downloads are cached in
build/cache/pdf.

Usage: python pdf_passages.py --output build/rdf/00-integrated.ttl
"""
import argparse
import collections
import re
import statistics
import sys
import urllib.request
import uuid
from pathlib import Path

import pypdf
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, XSD

ECH = Namespace("https://agriculture.ld.admin.ch/eCH-0264/1/")
SCHEMA = Namespace("http://schema.org/")
PASSAGE_ROOT = "https://agriculture.ld.admin.ch/inspections/passage/"
DOCUMENTS = Path("src/rdf/data/documents.ttl")
CACHE = Path("build/cache/pdf")

# Documents that are not transcribed because they are not a source of requirements for farms:
# collections of inspection points or texts optimised for inspectors, and directives that only
# regulate the inspection procedure or the data exchange of the authorities.
NOT_NORMATIVE = {
    "c23a8f59-5fb8-5431-9039-7530bac90b35": "BLW, Weisungen Acontrol: data exchange of the authorities",
    "25680cbf-80c4-5829-ba3b-6fb9ee0dcd49": "BLW, Weisungen VKKL: coordination of inspections, lists of inspection points",
    "ee251b1d-5f21-5dea-8001-59b1173d37c0": "BLW/BLV, Kontrollhandbuch Hygiene pflanzliche Primärproduktion: inspection manual",
    "140b22c8-d256-5772-9cb1-fc7dc14d03b9": "BLV, Technische Weisungen amtliche Kontrollen Primärproduktion: inspection points",
    # The animal welfare control manuals cite only TSchG, TSchV and Nutz-HaustierV as a whole. There is no
    # delegation norm: Art. 32 para. 1 TSchG and Art. 209 para. 1 TSchV only empower the FSVO to issue technical
    # ordinances (done with the Nutz-HaustierV); Art. 208 para. 1 TSchV is a supervisory power over the cantons.
    "e20b9756-deda-5cca-872e-87d1f7e4d90b": "BLV, Tierschutz-Kontrollhandbuch Schweine: inspection manual",
    "6cae1f1d-a2c7-5fe4-89c4-e3a35c5896de": "BLV, Tierschutz-Kontrollhandbuch Rinder: inspection manual",
    "39980db8-e6ff-5c75-b316-041f76ac9612": "SwissGAP, Übersicht über die Kontrollpunkte FGK: inspection points",
}

BULLET = re.compile(r"^[■•▪●◦\-–—]\s+")
NUMBERED = re.compile(r"^(\d{1,2}(?:\.\d{1,3}){0,4})\.?\s+(\S.*)$")      # «2.4.1 Heading» or «2.4. Heading»
LETTER = re.compile(r"^([a-z])[.)]\s+(\S.*)$")                           # «a. text» or «a) text»
PART = re.compile(r"^Teil\s+([IVX]+)\s*(?:[:–-]\s*(.*))?$")              # «Teil II: Pflanzenbau»
ANNEX = re.compile(r"^Anhang\s+(\d{1,2}[a-z]?)(?:\s*[:–-]\s*(.*))?$")       # «Anhang 9: Sanktionsreglement», «Anhang 2a»
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10}
TOC_LINE = re.compile(r"(\.{4,}|…{2,})\s*\d{0,3}\s*$|\s{2,}\d{1,3}\s*$")
FOOTER = re.compile(r"(Seite|Page)\s+\d+\s+(von|/|de)\s+\d+\s*$")


# ------------------------------------------------------------------ text extraction
def pages_of(document, url):
    path = CACHE / (str(document).rsplit("/", 1)[1] + ".pdf")
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (prototype data pipeline)"})
        path.write_bytes(urllib.request.urlopen(request, timeout=180).read())
    reader = pypdf.PdfReader(path)
    # text chunks with their font size; footnotes, headers and footers are set in a clearly smaller size
    chunks = []
    for page in reader.pages:
        found = []
        page.extract_text(visitor_text=lambda text, cm, tm, font, size: found.append(
            (text, abs(size * (tm[3] or tm[0] or 1) * (cm[3] or 1)))))
        chunks.append(found)
    sizes = collections.Counter()
    for found in chunks:
        for text, size in found:
            sizes[round(size, 1)] += len(text.strip())
    body = sizes.most_common(1)[0][0] if sizes else 0
    pages = []
    for found in chunks:
        pieces = []
        for t, size in found:
            if size >= 0.85 * body or not t.strip():
                pieces.append(t)
            elif t.strip() in ("2", "3"):                 # superscript of m², m³ (smaller font)
                last = next((i for i in range(len(pieces) - 1, -1, -1) if pieces[i].strip()), None)
                if last is not None and re.search(r"(?<![A-Za-zÄÖÜäöü])[cdk]?m\s*$", pieces[last]):
                    tail = pieces[last][len(pieces[last].rstrip()):]
                    pieces[last] = pieces[last].rstrip() + ("²" if t.strip() == "2" else "³") + tail
        text = "".join(pieces)
        pages.append([line.rstrip() for line in text.split("\n")])
    return pages


def strip_furniture(pages):
    """Removes running headers and footers: lines in the first or last three lines of a page that
    repeat on many pages (digits ignored) or end with the page number."""
    norm = lambda line: re.sub(r"\d+", "#", line.strip())
    zone = collections.Counter()
    for page in pages:
        lines = [l for l in page if l.strip()]
        for line in set(lines[:3] + lines[-3:]):
            zone[norm(line)] += 1
    limit = max(3, len(pages) // 10)
    offsets = collections.Counter()                    # printed page number minus PDF page index
    for number, page in enumerate(pages, 1):
        lines = [l for l in page if l.strip()]
        for line in lines[:3] + lines[-3:]:
            ends = re.search(r"(\d{1,3})\s*$", line)
            if ends:
                offsets[int(ends.group(1)) - number] += 1
    offset = offsets.most_common(1)[0][0] if offsets and offsets.most_common(1)[0][1] >= limit else 0
    out = []
    for number, page in enumerate(pages, 1):
        lines = [l for l in page if l.strip()]
        keep = []
        for i, line in enumerate(lines):
            edge = i < 3 or i >= len(lines) - 3
            ends = re.search(r"(\d{1,3})\s*$", line)
            repeated = zone[norm(line)] >= (limit if len(line.strip()) <= 80 else max(limit, len(pages) // 3))
            if edge and (repeated or (ends and int(ends.group(1)) - number == offset and len(line) > 3)
                         or re.fullmatch(r"\s*(Seite|Page)?\s*\d+(\s*(von|/)\s*\d+)?\s*", line)):
                continue
            keep.append(line.strip())
        out.append(keep)
    return out


def join_lines(lines):
    """Joins PDF lines into paragraphs; bullets start a new line «– »."""
    widths = [len(l) for l in lines if len(l) > 20]
    full = statistics.median(widths) if widths else 80
    text, previous = "", ""
    for line in lines:
        bullet = BULLET.match(line)
        if bullet:
            line = "– " + line[bullet.end():]
        if not text:
            text = line
            previous = line
            continue
        elif bullet or text.endswith(":"):
            text += "\n" + line
        elif text.endswith("-") and line[:1].islower():
            text = text[:-1] + line                     # hyphenation «Knos-pe» -> «Knospe»
        elif text.endswith("-"):
            text += line                                # compounds «Bio-Verordnung»
        elif len(previous) < 0.6 * full and text[-1:] in ".!?":
            text += "\n" + line                         # short previous line: paragraph break
        else:
            text += " " + line
        previous = line
    return text.strip()


# ------------------------------------------------------------------ sections
def successor(previous, candidate):
    """Is the numbering «candidate» a plausible next section after «previous»?"""
    if not previous:
        return candidate[0] in (0, 1, 2) and all(n in (0, 1) for n in candidate[1:])   # start of a numbering
    if candidate[:len(previous)] == previous and len(candidate) == len(previous) + 1:
        return candidate[-1] in (0, 1, 2)               # first child (one may be missing)
    for k in range(len(previous)):
        if candidate[:k] == previous[:k] and len(candidate) >= k + 1 and 1 <= candidate[k] - previous[k] <= 3:
            return all(n in (0, 1) for n in candidate[k + 1:])   # next sibling, possibly with first children
    return False


def drop_contents(pages):
    """Removes table-of-contents lines: in the first pages, pages on which many lines end with a
    page number are tables of contents; their numbered or page-referencing lines are dropped."""
    limit = max(4, len(pages) // 6)
    out = []
    for number, page in enumerate(pages, 1):
        refs = [l for l in page if re.search(r"\s\d{1,3}$", l)]
        if number <= limit and page and (len(refs) >= 0.3 * len(page) or any(
                re.fullmatch(r"(Inhaltsverzeichnis|Inhalt)", l.strip()) for l in page)):
            ref = lambda l: re.search(r"\s\d{1,3}$", l)
            page = [l for i, l in enumerate(page) if not ref(l) and not re.fullmatch(r"(Inhaltsverzeichnis|Inhalt)", l.strip())
                    and not (i + 1 < len(page) and ref(page[i + 1]) and (NUMBERED.match(l) or PART.match(l) or ANNEX.match(l)))]
            # (the last condition: an entry that wraps onto a second line ending with the page number)
        out.append(page)
    return out


def normalise_number(line):
    """«7. 2 .1 Haltung» -> «7.2.1 Haltung»: spaces inside a section number at the start of a line."""
    m = re.match(r"^(\d{1,2}(?:\s*\.\s*\d{1,3}){1,4})(\s*\.)?(\s+)(?=\S)", line)
    if m and re.search(r"\s", m.group(1)):
        return re.sub(r"\s+", "", m.group(1)) + (m.group(2) or "").strip() + " " + line[m.end():]
    return line


ORPHAN = re.compile(r"^(\d{1,2}(?:\.\d{1,3}){0,4})\.?$")


def attach_orphan_numbers(flat):
    """Some PDFs set section numbers in a margin column: pypdf returns a run of bare numbers
    («4.3», «4.3.1», «4.3.2») and the headings later as short lines. A run of at least two
    numbers that follow each other (successor()) is paired, in order, with the next heading-like
    lines before the next numbered line; numbers that find no heading stay text."""
    # 1. a numbered heading that follows a bare number with the same number on the same or the next
    #    page (table layouts print group headings at the end of the page) moves to the bare number
    flat, first, used, drop = list(flat), {}, set(), set()
    for i, (page, line) in enumerate(flat):
        m = ORPHAN.match(line.strip())
        if m:
            first.setdefault(m.group(1), i)
        m = NUMBERED.match(line)
        if m and m.group(1) in first and first[m.group(1)] not in used and page - flat[first[m.group(1)]][0] <= 1:
            j = first[m.group(1)]
            flat[j] = (flat[j][0], f"{m.group(1)} {m.group(2).strip()}")
            used.add(j); drop.add(i)
    flat = [x for i, x in enumerate(flat) if i not in drop]

    # 2. runs of bare numbers are paired with the following heading-like lines
    out, i = [], 0
    while i < len(flat):
        run = []
        j = i
        while j < len(flat) and ORPHAN.match(flat[j][1].strip()):
            number = [int(n) for n in ORPHAN.match(flat[j][1].strip()).group(1).split(".")]
            if run and not successor(run[-1][1], number):
                break
            run.append((flat[j], number))
            j += 1
        if len(run) < 2 or not any("." in r[0][1] for r in run):
            out.append(flat[i]); i += 1
            continue
        queue, k, rest = [r[0] for r in run], j, []
        while k < len(flat) and queue and not NUMBERED.match(flat[k][1]) and not ORPHAN.match(flat[k][1].strip()):
            page, line = flat[k]
            heading_like = (len(line) <= 70 and line[:1].isupper() and not line.rstrip().endswith((".", ",", ";", ":"))
                            and ":" not in line and not BULLET.match(line))
            if heading_like:
                rest.append((page, queue.pop(0)[1].strip().rstrip(".") + " " + line))
            else:
                rest.append((page, line))
            k += 1
        out.extend(queue)                               # numbers without heading stay text
        out.extend(rest)
        i = k
    return out


def best_chain(candidates):
    """Chooses the numbered lines that are section headings: the longest chain in which every number
    is a plausible successor of the previous one (successor()). A new numbering block may start at
    a plausible first number, at a cost. Returns {line index: block number}."""
    RESTART, WINDOW = 3, 400
    score, back, starts = [], [], []
    for j, (_, number) in enumerate(candidates):
        best, prev = (1 - (RESTART if j else 0), None) if successor(None, number) else (float("-inf"), None)
        for i in range(max(0, j - WINDOW), j):
            if score[i] + 1 > best and successor(candidates[i][1], number):
                best, prev = score[i] + 1, i
        score.append(best)
        back.append(prev)
    if not candidates or max(score) == float("-inf"):
        return {}
    j = max(range(len(score)), key=lambda k: (score[k], k))
    chain = []
    while j is not None:
        chain.append(j)
        j = back[j]
    chain.reverse()
    blocks, block = {}, 0
    for position, j in enumerate(chain):
        if back[j] is None:
            block += 1
        blocks[candidates[j][0]] = block
    return blocks


def sections(pages):
    """Sections in document order: dicts with key, number label, heading, lines and first page.
    Containers («Teil II», «Anhang 9») restart the numbering. Within a container, best_chain()
    decides which numbered lines are headings. A block of nearly empty sections is discarded as
    a table of contents."""
    flat = []
    dots = re.compile(r"(\.{4,}|…{2,})\s*\d{0,3}\s*$")
    for n, page in enumerate(drop_contents(pages), 1):
        for i, line in enumerate(page):
            following = page[i + 1] if i + 1 < len(page) else ""
            if dots.search(line) or (TOC_LINE.search(line) and (NUMBERED.match(line) or PART.match(line))) or (
                    dots.search(following) and (NUMBERED.match(line) or PART.match(line) or ANNEX.match(line))):
                continue                                # table of contents (entries may wrap onto a second line)
            if FOOTER.search(line) and len(line) < 140:
                continue                                # footer «… Seite 2 von 8»
            flat.append((n, line))

    flat = attach_orphan_numbers([(n, normalise_number(line)) for n, line in flat])

    # containers: «Teil II», «Anhang 9»; they only increase, running headers repeat them
    containers, rank = {}, {}
    for at, (_, line) in enumerate(flat):
        m = PART.match(line) or ANNEX.match(line)
        if m and len(line) < 120 and not re.search(r"\d{2}\.\d{2}\.\d{4}|\s\d{1,3}$", line):
            kind = "Teil" if line.startswith("Teil") else "Anhang"
            value = ROMAN.get(m.group(1), 0) if kind == "Teil" else (
                int(re.match(r"\d+", m.group(1)).group(0)) + (ord(m.group(1)[-1]) - 96) / 100 if m.group(1)[-1].isalpha()
                else int(m.group(1)))
            if value > rank.get(kind, 0):
                rank[kind] = value
                containers[at] = (f"{kind} {m.group(1)}", (m.group(2) or "").strip())

    # headings: best chain of numbers within each container
    headings, bounds = {}, sorted(containers) + [len(flat)]
    for start, end in zip([0] + bounds[:-1], bounds):
        candidates = []
        for at in range(start, end):
            m = NUMBERED.match(flat[at][1])
            if m and at not in containers:
                if "." not in m.group(1) and re.search(r"[a-zäöü]{2,}\.\s+[A-ZÄÖÜ]", m.group(2)):
                    continue                            # «10 Aren gross sind. …»: a number in running text
                candidates.append((at, [int(n) for n in m.group(1).split(".")]))
        headings.update(best_chain(candidates))

    container, numbering, letter, current, out, block_start, last_block = None, None, None, None, [], 0, 0
    for at, (page_no, line) in enumerate(flat):
        if at in containers:
            container, head = containers[at]
            numbering, letter, last_block = None, None, 0
            current = {"key": container, "label": "", "head": head, "lines": [], "page": page_no}
            out.append(current)
            block_start = len(out)
            continue
        if at in headings:
            block = headings[at]
            if block != last_block:
                found = out[block_start:]
                if last_block and found and sum(len(s["lines"]) for s in found) <= 1.5 * len(found):
                    del out[block_start:]               # nearly empty block: a table of contents
                block_start, last_block = len(out), block
            m = NUMBERED.match(line)
            numbering, letter = [int(n) for n in m.group(1).split(".")], None
            rest = m.group(2).strip()
            label = ".".join(map(str, numbering))
            heading = rest if len(rest) <= 100 and not rest.endswith((".", ";", ",")) else ""
            if re.fullmatch(r"\+{1,3}", rest):
                heading = ""                            # level marker of a checkpoint («++»): part of the text
            prefix = (f"{container}/" if container else "") + (f"Block {block}/" if block > 1 else "")
            current = {"key": prefix + label, "label": label, "block": block,
                       "head": heading, "lines": [] if heading else [rest], "page": page_no}
            out.append(current)
            continue
        m = LETTER.match(line)
        if m and numbering and current and ord(m.group(1)) == (ord(letter) + 1 if letter else ord("a")):
            letter = m.group(1)
            base = current["key"].rsplit(".", 1)[0] if current.get("letter") else current["key"]
            rest = m.group(2).strip()
            head = re.match(r"^([A-ZÄÖÜ][^:.]{1,40}):\s+(.*)$", rest)
            current = {"key": f"{base}.{letter}", "label": current["label"], "letter": letter,
                       "head": head.group(1) if head else "", "lines": [head.group(2) if head else rest], "page": page_no}
            out.append(current)
            continue
        if current is not None:
            if current["head"] and not current["lines"] and len(line) < 80 and (
                    re.search(r"(\b(und|oder|sowie|für|von|der|die|das|des|mit|zu|in|an|auf|bei)|[-,–])$", current["head"])
                    or (line[:1].islower() and not line.endswith("."))):
                current["head"] += ("" if current["head"].endswith("-") else " ") + line   # heading on two lines
                continue
            current["lines"].append(line)
    return out


CHECKLIST_INDEX = re.compile(r"(?:^|(?<=[A-Z]))(\d{1,2})\.(\d{1,2})\.(\d{1,2})\s+(?:SGAP\s+)?", re.M)  # line start or after «F G K»
CHECKLIST_NOISE = re.compile(
    r"^(Krit\. Ja Nein|Bemerkungen|und Korrekturmassnahmen|Index Programme FGK.*|[Dd]okumente sowie Interpretationen|"
    r"Stand:.*|(ÖLN\s+)?(SGA\s+)?(\+\+|\+-|\+)?\s*(F\s*)?(G\s*)?(K\s*)?|Kontrolleur:?)$")


def checklist_sections(path):
    """Fallback for checklists whose item numbers («1.4.4») are set in a small font and whose items run
    bottom-up in the text stream (SwissGAP/Suisse Garantie). Reads the plain text, cuts it at the
    three-level numbers and sorts the items by number. «1.4.0» and «1.0.0» are headings and get the
    keys «1.4» and «1». Returns [] if fewer than 20 items are found."""
    items = {}
    for n, page in enumerate(pypdf.PdfReader(path).pages, 1):
        text = page.extract_text() or ""
        hits = list(CHECKLIST_INDEX.finditer(text))
        for k, hit in enumerate(hits):
            end = hits[k + 1].start() if k + 1 < len(hits) else len(text)
            lines = [l.strip() for l in text[hit.end():end].splitlines()]
            lines = [l for l in lines if l and not CHECKLIST_NOISE.match(l)]
            numbers = [int(g) for g in hit.groups()]
            while numbers and numbers[-1] == 0:
                numbers.pop()
            key = ".".join(map(str, numbers))
            if not key or key in items:
                continue
            heading = len(numbers) < 3
            items[key] = {"key": key, "label": key, "head": " ".join(lines[0].split()) if heading and lines else "",
                          "lines": lines[1:] if heading else lines, "page": n}
    if len(items) < 20:
        return []
    return [items[k] for k in sorted(items, key=lambda k: [int(x) for x in k.split(".")])]


def toc_sections(pages):
    """Fallback for documents without section numbers: split at the headings listed in the table of
    contents («Fruchtfolge  12»), found in the body in the same order. Returns [] if fewer than five match."""
    limit = max(4, len(pages) // 6)
    entries = []
    for page in pages[:limit]:
        for line in page:
            m = re.fullmatch(r"([A-ZÄÖÜ«][^.…]{2,90}?)\s*(\.{3,}|…+)?\s+(\d{1,3})", line.strip())
            if m and not NUMBERED.match(line):
                entries.append(m.group(1).strip())
    if len(entries) < 5:
        return []
    flat = [(n, line.strip()) for n, page in enumerate(pages, 1) for line in page]
    start = next((i for i, (n, _) in enumerate(flat) if n > limit), 0)
    out, at = [], start
    for title in entries:
        hit = next((i for i in range(at, len(flat)) if flat[i][1] == title), None)
        if hit is None:
            continue
        out.append({"key": f"Abschnitt {len(out) + 1}", "label": "", "head": title, "lines": [], "page": flat[hit][0],
                    "toc": True, "at": hit})
        at = hit + 1
    if len(out) < 5:
        return []
    bounds = [s_["at"] for s_ in out] + [len(flat)]
    for k, s_ in enumerate(out):
        s_["lines"] = [line for _, line in flat[bounds[k] + 1:bounds[k + 1]]]
    return out


def page_sections(pages):
    """Last fallback for documents without numbering and table of contents (checklists, fact sheets): one
    passage per page."""
    return [{"key": f"S. {n}", "label": "", "head": "", "lines": list(page), "page": n, "page_section": True}
            for n, page in enumerate(pages, 1) if any(line.strip() for line in page)]


def parent_key(key):
    head, _, tail = key.rpartition("/")
    prefix = head + "/" if head else ""
    if re.fullmatch(r"[\d.]+\.[a-z]", tail):
        return prefix + tail.rsplit(".", 1)[0]
    if tail.startswith(("Abschnitt ", "S. ")):
        return head or None
    if "." in tail:
        return prefix + tail.rsplit(".", 1)[0]
    return head or None


def citation(section, abbr):
    """E.g. «Kap. 2.4 Bst. f Reglement Natura-Beef», «Teil II Kap. 1.2.7 Bio Suisse Richtlinien 2026»."""
    if section.get("toc"):
        return f"Abschnitt «{section['head']}» {abbr}"
    if section.get("page_section"):
        return f"{section['key']} {abbr}"
    parts = []
    head = section["key"].split("/")[0]
    if head.startswith(("Teil ", "Anhang ")):
        parts.append(head)
    if section["label"]:
        parts.append(f"Kap. {section['label']}")
    if section.get("letter"):
        parts.append(f"Bst. {section['letter']}")
    return " ".join(parts + [abbr])


# ------------------------------------------------------------------ main
def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    graph = Graph()
    output = Path(args.output)
    if output.exists() and output.stat().st_size:
        graph.parse(output, format="turtle")          # keep the output of earlier pipeline scripts

    documents = Graph().parse(DOCUMENTS, format="turtle")
    for document in sorted(documents.subjects(RDF.type, SCHEMA.DigitalDocument)):
        url = str(documents.value(document, SCHEMA.url) or "")
        if not url.lower().endswith(".pdf") or str(document).rsplit("/", 1)[1] in NOT_NORMATIVE:
            continue
        abbr = str(documents.value(document, SCHEMA.alternateName) or documents.value(document, SCHEMA.name))
        try:
            pages = strip_furniture(pages_of(document, url))
        except Exception as error:                     # unreachable or unreadable PDF: skip, do not fail the build
            print(f"  {url}: {error}", file=sys.stderr)
            continue
        found = sections(pages)
        if len(found) < 5:                              # small-font item numbers of checklists
            found = checklist_sections(CACHE / (str(document).rsplit("/", 1)[1] + ".pdf")) or found
        toc = toc_sections(pages)
        if len(found) < 5 or len(toc) > 2 * len(found):  # no usable numbering: table of contents, else pages
            found = toc or (found if len(found) >= 5 else page_sections(pages))
        keys = set()
        for position, section in enumerate(found, 1):
            key = section["key"]
            if key in keys:
                continue
            keys.add(key)
            node = URIRef(PASSAGE_ROOT + str(uuid.uuid5(uuid.NAMESPACE_URL, f"{document}#{key}")))
            parent = parent_key(key)
            while parent and parent not in keys:
                parent = parent_key(parent)
            graph.add((node, RDF.type, ECH.Passage))
            graph.add((node, SCHEMA.identifier, Literal(key)))
            graph.add((node, SCHEMA.position, Literal(position, datatype=XSD.integer)))
            graph.add((node, SCHEMA.isPartOf, URIRef(PASSAGE_ROOT + str(uuid.uuid5(uuid.NAMESPACE_URL, f"{document}#{parent}")))
                       if parent else document))
            graph.add((node, SCHEMA.name, Literal(citation(section, abbr), lang="de")))
            if section["head"]:
                graph.add((node, SCHEMA.headline, Literal(section["head"], lang="de")))
            text = join_lines(section["lines"])
            if text:
                graph.add((node, SCHEMA.text, Literal(text, lang="de")))
            graph.add((node, SCHEMA.pageStart, Literal(section["page"], datatype=XSD.integer)))
            graph.add((node, SCHEMA.url, URIRef(f"{url}#page={section['page']}")))
        print(f"  {abbr[:60]}: {len(keys)} passages")

    graph.serialize(output, format="turtle")
    print(f"Wrote {len(graph)} triples to {output}")


if __name__ == "__main__":
    main()
