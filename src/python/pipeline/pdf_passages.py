"""
Passages (eCH-0264:Passage) from PDF documents of private organisations.

Reads every schema:DigitalDocument in src/rdf/data/documents.ttl whose schema:url
is a PDF and whose publisher is not a government organisation, extracts the text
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
ORGANIZATIONS = Path("src/rdf/data/organizations.ttl")
CACHE = Path("build/cache/pdf")

BULLET = re.compile(r"^[■•▪●◦\-–—]\s+")
NUMBERED = re.compile(r"^(\d{1,2}(?:\.\d{1,3}){0,4})\.?\s+(\S.*)$")      # «2.4.1 Heading» or «2.4. Heading»
LETTER = re.compile(r"^([a-z])[.)]\s+(\S.*)$")                           # «a. text» or «a) text»
PART = re.compile(r"^Teil\s+([IVX]+)\s*(?:[:–-]\s*(.*))?$")              # «Teil II: Pflanzenbau»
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
    return [[line.rstrip() for line in (page.extract_text() or "").split("\n")] for page in reader.pages]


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
            if edge and (zone[norm(line)] >= limit or (ends and int(ends.group(1)) - number == offset and len(line) > 3)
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
        return candidate[0] in (0, 1, 2) and all(n in (0, 1) for n in candidate[1:])
    if candidate[:len(previous)] == previous and len(candidate) == len(previous) + 1:
        return candidate[-1] in (0, 1)                  # first child
    for k in range(len(previous)):
        if candidate[:k] == previous[:k] and len(candidate) >= k + 1 and 1 <= candidate[k] - previous[k] <= 3:
            return all(n in (0, 1) for n in candidate[k + 1:])   # next sibling, possibly with first children
    return False


def sections(pages):
    """Yields (key, number label, heading, lines, first page) in document order."""
    part, numbering, letter, current, out = None, None, None, None, []
    for page_no, page in enumerate(pages, 1):
        for line in page:
            if re.search(r"(\.{4,}|…{2,})\s*\d{0,3}\s*$", line) or (
                    TOC_LINE.search(line) and (NUMBERED.match(line) or PART.match(line))):
                continue                                # table of contents
            if FOOTER.search(line) and len(line) < 140:
                continue                                # footer «… Seite 2 von 8»
            m = PART.match(line)
            if m and len(line) < 120 and ROMAN.get(m.group(1), 0) > ROMAN.get(part, 0) \
                    and not re.search(r"\d{2}\.\d{2}\.\d{4}", line):   # parts only increase; headers carry dates
                part, numbering, letter = m.group(1), None, None
                current = {"key": f"Teil {part}", "label": f"Teil {part}", "head": (m.group(2) or "").strip(), "lines": [], "page": page_no}
                out.append(current)
                continue
            m = NUMBERED.match(line)
            if m:
                number = [int(n) for n in m.group(1).split(".")]
                if successor(numbering, number):
                    numbering, letter = number, None
                    rest = m.group(2).strip()
                    label = ".".join(map(str, number))
                    heading = rest if len(rest) <= 100 and not rest.endswith((".", ";", ",")) else ""
                    current = {"key": (f"Teil {part}/" if part else "") + label, "label": label,
                               "head": heading, "lines": [] if heading else [rest], "page": page_no}
                    out.append(current)
                    continue
            m = LETTER.match(line)
            if m and numbering and current and ord(m.group(1)) == (ord(letter) + 1 if letter else ord("a")):
                letter = m.group(1)
                base = (f"Teil {part}/" if part else "") + ".".join(map(str, numbering))
                rest = m.group(2).strip()
                head = re.match(r"^([A-ZÄÖÜ][^:.]{1,40}):\s+(.*)$", rest)
                current = {"key": f"{base}.{letter}", "label": ".".join(map(str, numbering)), "letter": letter,
                           "head": head.group(1) if head else "", "lines": [head.group(2) if head else rest], "page": page_no}
                out.append(current)
                continue
            if current is not None:
                current["lines"].append(line)
    return out


def parent_key(key):
    head, _, tail = key.rpartition("/")
    prefix = head + "/" if head else ""
    if re.fullmatch(r"[\d.]+\.[a-z]", tail):
        return prefix + tail.rsplit(".", 1)[0]
    if "." in tail:
        return prefix + tail.rsplit(".", 1)[0]
    return head or None


def citation(section, abbr):
    parts = []
    key = section["key"]
    if key.startswith("Teil "):
        parts.append(key.split("/")[0])
    if section["label"] and not section["label"].startswith("Teil"):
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
    organizations = Graph().parse(ORGANIZATIONS, format="turtle")
    for document in sorted(documents.subjects(RDF.type, SCHEMA.DigitalDocument)):
        url = str(documents.value(document, SCHEMA.url) or "")
        publisher = documents.value(document, SCHEMA.publisher)
        if not url.lower().endswith(".pdf") or (publisher, RDF.type, SCHEMA.GovernmentOrganization) in organizations:
            continue
        abbr = str(documents.value(document, SCHEMA.alternateName) or documents.value(document, SCHEMA.name))
        try:
            pages = strip_furniture(pages_of(document, url))
        except Exception as error:                     # unreachable or unreadable PDF: skip, do not fail the build
            print(f"  {url}: {error}", file=sys.stderr)
            continue
        found = sections(pages)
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
