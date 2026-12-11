"""
Inspection points of the FOAG Acontrol master list («Landwirtschaftliche Kontrollrubriken»).

Reads the master list XML and writes one Turtle file per rubric family to
src/rdf/data/inspection_points/ (acontrol_NN_<topic>.ttl). Every rubric becomes a
checklist (eCH-0264:Checklist). Inspection points are simplified:

  - Within a rubric family (first two digits of the rubric, e.g. 03 animal welfare),
    points with the same name are one inspection point if all their descriptions are
    nearly the same (similarity >= SIMILARITY between every pair) and contain the same
    numbers. Different thresholds, areas or ages are different requirements. Points with the same name but clearly different descriptions
    stay separate (e.g. «Voraussetzungen und Auflagen» per type of biodiversity area).
  - Nearly identical descriptions are merged: if one variant contains the others, it
    is used; otherwise the merged text is taken from acontrol_merged_descriptions.yaml,
    which is maintained by hand. There, «split: true» keeps the descriptions of a group
    apart when they differ in content after all. Unresolved merges are listed in
    build/acontrol_unresolved_merges.yaml.
  - Suggested sanctions, possible defects and focus points are not taken over yet.
  - Every source point stays as an identifier (versionStableId with its conjunctElementId),
    so results from Acontrol can still be mapped.

The links from inspection points to conditions (eCH-0264:checks) are maintained by hand
directly in the generated files: they are read before the files are written again and
kept for the same inspection point.

Usage: python src/python/import/acontrol_masterlist.py [--xml path/to/Masterliste.xml]
"""
import argparse
import collections
import difflib
import io
import re
import urllib.request
import uuid
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

ROOT = "https://agriculture.ld.admin.ch/inspections/"
URL = "https://www.blw.admin.ch/dam/de/sd-web/KDcHFyWZPHes/Masterliste%202026.zip"
CACHE = Path("build/cache/acontrol/Masterliste 2026.xml")
OUT = Path("src/rdf/data/inspection_points")
MERGES = Path(__file__).with_name("acontrol_merged_descriptions.yaml")
UNRESOLVED = Path("build/acontrol_unresolved_merges.yaml")
MASTER_LIST = "document:04e69d1d-300d-5e46-bace-f176d90913a7"
FOAG = "organization:abd289cb-3c63-57a9-b502-7458df457e04"
YEAR = "2026"
SIMILARITY = 0.85
LANGS = ("de", "fr", "it")

FAMILIES = {
    "01": ("hygiene", "Hygiene, Milchhygiene und Tierarzneimittel"),
    "02": ("tiergesundheit", "Tiergesundheit und Tierverkehr"),
    "03": ("tierschutz", "Tierschutz"),
    "04": ("umwelt", "Gewässer-, Natur- und Umweltschutz (Grundanforderungen)"),
    "05": ("beitragsvoraussetzungen", "Allgemeine Beitragsvoraussetzungen"),
    "06": ("flaechen_tierbestaende", "Flächendaten und Tierbestände"),
    "07": ("oeln", "Ökologischer Leistungsnachweis"),
    "08": ("biodiversitaet", "Biodiversitätsförderflächen"),
    "09": ("bio", "Biologische Landwirtschaft"),
    "11": ("gmf", "Graslandbasierte Milch- und Fleischproduktion"),
    "12": ("tierwohl", "Tierwohlbeiträge (BTS, RAUS, Weidebeitrag)"),
    "13": ("phasenfuetterung", "Stickstoffreduzierte Phasenfütterung"),
    "14": ("soemmerung", "Sömmerung"),
    "15": ("in_situ", "In-situ-Erhaltung"),
    "16": ("psm_verzicht", "Verzicht auf Pflanzenschutzmittel"),
    "18": ("bodenfruchtbarkeit", "Bodenfruchtbarkeit"),
    "19": ("stickstoff", "Effizienter Stickstoffeinsatz"),
    "20": ("gewaesserschutz", "Gewässerschutz"),
    "30": ("luftreinhaltung", "Luftreinhaltung"),
}

# Program a rubric is used for (eCH-0264:appliesTo), as the first characters of the program UUID
# in src/rdf/data/programs.ttl. Rubrics on statutory requirements (hygiene, animal welfare etc.)
# have no program.
PROGRAMS = {
    "05.01": ["676c957e"], "06.01": ["676c957e"], "06.02": ["64f06f42"], "06.03": ["676c957e"], "06.04": ["676c957e"],
    **{f"07.{n:02d}": ["3cf5bfe9"] for n in range(1, 14)},
    "08.01": ["1c18554f"], "08.02": ["4e9eeea4"], "08.03": ["596a0609"], "08.04": ["7ff96d3b"], "08.05": ["8cdf314f"],
    "08.06": ["792a4fc7"], "08.07": ["0e93d145"], "08.08": ["7f25dea6"], "08.09": ["492f856c"], "08.10": ["3a77ac2b"],
    "08.11": ["849ee47e"], "08.12": ["309fae3e"], "08.13": ["487b57e5"], "08.14": ["487b57e5"], "08.15": ["afc15239"],
    "08.17": ["882655a0"], "08.18": ["db1c0d1a"], "08.19": ["209b4314"], "08.20": ["af986fd4"], "08.21": ["96d9233d"],
    "08.22": ["9a417a00"], "08.23": ["745b5db0"], "08.24": ["23272f57"], "08.25": ["ae057ae0"],
    "08.26": ["3cf5bfe9"], "08.27": ["3cf5bfe9"], "08.28": ["3cf5bfe9"], "08.29": ["10a9d79e"], "08.40": ["a63f7da1"],
    **{f"09.{n:02d}": ["088cecef"] for n in range(1, 12)},
    "11.01": ["2d53c282"],
    "12.01": ["c710958c"], "12.02": ["57784514"], "12.03": ["8a765e73"], "12.04": ["640376e4"], "12.05": ["62135bcc"],
    "12.06": ["4c72683c"], "12.20": ["2d6c9fbd"], "12.21": ["7817acc4"], "12.22": ["f8c47138"], "12.23": ["0072075f"],
    "12.24": ["6e320c42"], "12.25": ["e7020962"], "12.26": ["01512a53"], "12.30": ["33e18754"], "12.31": ["33e18754"],
    "13.05": ["4cff822d"],
    "14.01": ["c9073425"], "14.02": ["c9073425"], "14.03": ["c9073425"], "14.04": ["5211fc74"], "14.05": ["052a61d0"],
    "14.06": ["c9073425"], "14.07": ["9d8ff6af"],
    "15.01": ["4ef49282"],
    "16.01": ["d059f94d"], "16.02": ["511cfc8e"], "16.03": ["a7c2b9fc"], "16.04": ["9905125a"], "16.05": ["e850fc52"],
    "18.01": ["6dc43c2d"], "18.02": ["4a5b82f2"], "19.01": ["2b4adfd3"],
}


def uid(key):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, ROOT + key))


def norm(text):
    return re.sub(r"\s+", " ", text or "").strip()


def q(text):
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def names(element, path):
    return {lang: norm(element.findtext(f"{path}/name{lang.capitalize()}")) for lang in LANGS}


def load_xml(path):
    if path:
        return ET.parse(path).getroot()
    if not CACHE.exists():
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        request = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (prototype data pipeline)"})
        with zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(request, timeout=180).read())) as z:
            CACHE.write_bytes(z.read(next(n for n in z.namelist() if n.endswith(".xml"))))
    return ET.parse(CACHE).getroot()


def program_iris():
    text = Path("src/rdf/data/programs.ttl").read_text(encoding="utf-8")
    return {m: f"program:{m}" for m in re.findall(r"^program:([0-9a-f-]{36}) a ", text, re.M)}


def numbers(text):
    """Numbers in a description (thresholds, areas, ages), without footnote markers like «1)»."""
    return sorted(re.findall(r"\d+(?:[.,]\d+)?", re.sub(r"\b\d\)", "", text)))


def similar(a, b):
    """Nearly the same wording and the same numbers: different numbers are different requirements."""
    return numbers(a) == numbers(b) and difflib.SequenceMatcher(None, a, b).ratio() >= SIMILARITY


def contained(short, long):
    """Are all sentences of «short» (nearly) contained in «long»?"""
    sentences = [s for s in re.split(r"(?<=[.:;])\s+", short) if s]
    return all(s in long or any(difflib.SequenceMatcher(None, s, t).ratio() > 0.9
                                for t in re.split(r"(?<=[.:;])\s+", long)) for s in sentences)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--xml", help="master list XML (default: download from blw.admin.ch)")
    args = parser.parse_args()
    root = load_xml(args.xml)
    programs = program_iris()
    merges = yaml.safe_load(MERGES.read_text(encoding="utf-8")) if MERGES.exists() else {}
    merges = merges or {}

    # ---------------------------------------------------------------- read
    rubrics, points = [], []
    for rubric in root.findall("rubric"):
        rid = norm(rubric.findtext("description/elementId"))
        rubrics.append({"id": rid, "stable": norm(rubric.findtext("description/versionStableId")),
                        "names": names(rubric, "description/elementShortName")})
        for order, point in enumerate(rubric.iter("point"), 1):
            defects = [names(d, ".") for d in point.findall("possibleDefect")]
            points.append({
                "rubric": rid, "family": rid[:2], "order": order,
                "stable": norm(point.findtext("description/versionStableId")),
                "conj": norm(point.findtext("description/conjunctElementId")),
                "names": names(point, "description/elementShortName"),
                "desc": names(point, "description/elementName"),
                "focus": point.findtext("isFKP") == "true",
                "defects": [d for d in defects if d["de"] and d["de"] != "Anderer Mangel"],
            })

    # ---------------------------------------------------------------- simplify
    by_name = collections.defaultdict(list)
    for p in points:
        by_name[(p["family"], p["names"]["de"])].append(p)
    merged, unresolved, used = [], {}, set()
    for (family, name), group in by_name.items():
        # complete-linkage clustering: every description in a cluster is similar to every other one;
        # points without description join the largest cluster
        clusters, empty = [], [p for p in group if not p["desc"]["de"]]
        for p in sorted((p for p in group if p["desc"]["de"]), key=lambda p: p["stable"]):
            for c in clusters:
                if all(similar(p["desc"]["de"], o["desc"]["de"]) for o in c):
                    c.append(p)
                    break
            else:
                clusters.append([p])
        if empty:
            if clusters:
                max(clusters, key=len).extend(empty)
            else:
                clusters.append(empty)
        for cluster in list(clusters):                  # clusters marked «split» by hand: one point per description
            key = min(p["stable"] for p in cluster)
            if merges.get(key, {}).get("split"):
                clusters.remove(cluster)
                parts = collections.defaultdict(list)
                for p in cluster:
                    parts[p["desc"]["de"]].append(p)
                clusters += list(parts.values())
        for cluster in clusters:
            key = min(p["stable"] for p in cluster)
            variants = sorted({p["desc"]["de"] for p in cluster if p["desc"]["de"]}, key=len, reverse=True)
            description = {lang: "" for lang in LANGS}
            if variants:
                longest = next(p for p in cluster if p["desc"]["de"] == variants[0])
                if all(contained(v, variants[0]) for v in variants[1:]):
                    description = dict(longest["desc"])
                elif key in merges:
                    description = {"de": norm(merges[key]["merged"]), "fr": "", "it": ""}
                else:
                    unresolved[key] = {"family": family, "name": name, "variants": variants}
                    description = dict(longest["desc"])
            if key in used:                             # a versionStableId that occurs in several points
                key = f"{key}/{family}/{name}"
            used.add(key)
            merged.append({"key": key, "family": family, "cluster": cluster, "description": description})

    # ---------------------------------------------------------------- keep hand-made links to conditions
    checks = collections.defaultdict(set)
    for path in sorted(OUT.glob("acontrol_*.ttl")) + [OUT / "checks.ttl"]:
        if not path.exists():
            continue
        block = None
        for line in path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^inspectionpoint:([0-9a-f-]{36})\b", line)
            if m:
                block = m.group(1)
            if block and "eCH-0264:checks" in line or (block and line.strip().startswith("condition:")):
                checks[block].update(re.findall(r"condition:[0-9a-f-]{36}", line))
            if line.rstrip().endswith(" ."):
                block = None

    # ---------------------------------------------------------------- write
    OUT.mkdir(parents=True, exist_ok=True)
    for family, (slug, title) in FAMILIES.items():
        lines = [f"# {'=' * 78}", f"# ACONTROL {family}: {title.upper()}", f"# {'=' * 78}", "#",
                 f"# Generated by src/python/import/acontrol_masterlist.py from the FOAG master list {YEAR}",
                 "# («Landwirtschaftliche Kontrollrubriken»). Do not edit by hand: change the script or",
                 "# acontrol_merged_descriptions.yaml and run it again. Exception: eCH-0264:checks (links",
                 "# to conditions) is maintained here by hand and kept when the file is generated again.",
                 "",
                 "@prefix checklist:       <https://agriculture.ld.admin.ch/inspections/checklist/> .",
                 "@prefix condition:       <https://agriculture.ld.admin.ch/inspections/condition/> .",
                 "@prefix document:        <https://agriculture.ld.admin.ch/inspections/document/> .",
                 "@prefix inspectionpoint: <https://agriculture.ld.admin.ch/inspections/inspection-point/> .",
                 "@prefix organization:    <https://agriculture.ld.admin.ch/inspections/organization/> .",
                 "@prefix program:         <https://agriculture.ld.admin.ch/inspections/program/> .",
                 "@prefix eCH-0264:        <https://agriculture.ld.admin.ch/eCH-0264/1/> .",
                 "@prefix schema:          <http://schema.org/> .",
                 "@prefix xsd:             <http://www.w3.org/2001/XMLSchema#> .", ""]
        lists = [r for r in rubrics if r["id"][:2] == family]
        if not lists:
            continue
        for r in lists:
            applies = [programs[iri] for prefix in PROGRAMS.get(r["id"][:5], [])
                       for iri in programs if iri.startswith(prefix)]
            lines += [f"checklist:{uid(f'checklist/acontrol/{r['id']}/{YEAR}')} a eCH-0264:Checklist ;",
                      "    schema:name " + ",\n        ".join(f"{q(r['names'][l])}@{l}" for l in LANGS if r["names"][l]) + " ;",
                      "    schema:identifier [",
                      "        a schema:PropertyValue ;",
                      '        schema:propertyID "Acontrol conjunctElementId" ;',
                      f"        schema:value {q(r['id'])}",
                      "    ], [",
                      "        a schema:PropertyValue ;",
                      '        schema:propertyID "Acontrol versionStableId" ;',
                      f"        schema:value {q(r['stable'])}",
                      "    ] ;",
                      f"    schema:publisher {FOAG} ;",
                      f"    schema:isBasedOn {MASTER_LIST} ;"]
            if applies:
                lines.append("    eCH-0264:appliesTo " + " ,\n        ".join(applies) + " ;")
            lines += [f'    schema:validFrom "{YEAR}-01-01"^^xsd:date ;', f'    schema:validThrough "{YEAR}-12-31"^^xsd:date .', ""]
        for point in sorted((m for m in merged if m["family"] == family),
                            key=lambda m: (min(p["rubric"] for p in m["cluster"]), min(p["order"] for p in m["cluster"]))):
            cluster, first = point["cluster"], point["cluster"][0]
            parts = sorted({p["rubric"] for p in cluster})
            ids = ",\n    ".join(f"[\n        a schema:PropertyValue ;\n        schema:propertyID \"Acontrol versionStableId\" ;\n"
                                   f"        schema:value {q(p['stable'])} ;\n        schema:name {q(p['conj'])}\n    ]"
                                   for p in sorted(cluster, key=lambda p: p["conj"]))
            iri = uid("inspection-point/acontrol/" + point["key"])
            lines += [f"inspectionpoint:{iri} a eCH-0264:InspectionPoint ;",
                      "    schema:name " + ",\n        ".join(f"{q(first['names'][l])}@{l}" for l in LANGS if first["names"][l]) + " ;"]
            if point["description"]["de"]:
                lines.append("    schema:description " + ",\n        ".join(
                    f"{q(point['description'][l])}@{l}" for l in LANGS if point["description"][l]) + " ;")
            lines += [f"    schema:identifier {ids} ;",
                      f"    schema:position {min(p['order'] for p in cluster)} ;",
                      "    schema:isPartOf " + " ,\n        ".join(
                          f"checklist:{uid(f'checklist/acontrol/{r}/{YEAR}')}" for r in parts) + " ;"]
            if checks.get(iri):
                lines.append("    eCH-0264:checks " + " ,\n        ".join(sorted(checks[iri])) + " ;")
            lines[-1] = lines[-1][:-2] + " ."
            lines.append("")
        (OUT / f"acontrol_{family}_{slug}.ttl").write_text("\n".join(lines), encoding="utf-8")

    UNRESOLVED.parent.mkdir(parents=True, exist_ok=True)
    UNRESOLVED.write_text(yaml.safe_dump(unresolved, allow_unicode=True, sort_keys=True, width=120), encoding="utf-8")
    print(f"{len(points)} source points in {len(rubrics)} rubrics -> {len(merged)} inspection points; "
          f"{len(unresolved)} merges without a hand-written description (see {UNRESOLVED})")


if __name__ == "__main__":
    main()
