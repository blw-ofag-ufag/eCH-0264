# Inspection points

This folder contains checklists (`eCH-0264:Checklist`) and their inspection points (`eCH-0264:InspectionPoint`):

| File | Content | Maintained |
|---|---|---|
| `acontrol_NN_<topic>.ttl` | FOAG Acontrol master list 2026: one file per rubric family (first two digits of the rubric, e.g. `acontrol_03_tierschutz.ttl`). Each rubric is a checklist. | by hand |
| `agricheck_natura_beef.ttl` | Natura-Beef checklist of Mutterkuh Schweiz on Agricheck | by hand |

All files are maintained by hand and tracked in git. Nothing in `src/` is written automatically. The Acontrol files were derived once from the master list 2026 by a script that is kept in the git history only (commit 53885d7). Links from inspection points to conditions (`eCH-0264:checks`) are added directly to the inspection points.

An inspection point does not define requirements itself. It checks one or more conditions (`eCH-0264:checks`), which are defined in `../conditions/`.

```mermaid
flowchart LR
  InspectionPoint["Inspection point"] -- isPartOf --> Checklist
  InspectionPoint -- checks --> Condition
  Checklist -- publisher --> Organization
  Checklist -- isBasedOn --> Document
```

## No repetition

Source systems repeat inspection points for technical reasons. The Acontrol master list 2026 has 2896 points in 143 rubrics; most repetitions differ only in the animal category or the suggested sanction. Here the checklists of the FOAG have 334 inspection points, and all source points are kept as identifiers, so results from Acontrol can still be mapped. Suggested sanctions, possible defects and focus points are not taken over yet.

An inspection point is a guide for the inspector: it bundles conditions that one person can check at one time in one place. It carries no requirement of its own. These rules follow from this:

- **Every inspection point checks at least one condition.** Data fields and collective points of the source systems that check nothing are not inspection points. Their identifiers are kept on the checklist they belonged to.
- **Same conditions, one point.** Two inspection points of the same checklist that check exactly the same conditions are one inspection point.
- **One point per topic.** Within a top checklist, a topic is one inspection point, however many sub-checklists it belongs to. «Beleuchtung» is one point for all species of «Tierschutz» and checks the conditions of all of them. Which conditions an inspector sees on a given farm follows from the programs and farm features of the conditions (`eCH-0264:appliesTo`, `eCH-0264:concerns`), not from the inspection point.
- **Bundled by place and time.** Points that are checked together are one point: the records at the desk, the stable interior, feeding and water, the outdoor run, a room or station of a plant. A bundle has about three to eight conditions and a name of its own in German, French and Italian («Auslauf und Weide», «Tierarzneimittel: Lagerung und Aufzeichnungen»).
- **Public law in a label checklist is a few points.** Where a label checklist restates requirements that the public inspection already checks, these are bundled by legal area and named «… (gesetzliche Anforderungen)», e.g. «Tierschutz (gesetzliche Anforderungen)». Such a point may check many conditions.
- **No more than about 20 points per checklist.** A checklist is what is inspected in one go.

A merged point keeps the identifiers of all source points. It has one description per language: where the source points had different descriptions, they are rewritten as one text that says each thing once. Its name is new where the source names differed.

Inspection points of different publishers that check the same facts are not merged: they belong to different checklists. They point to the **same conditions** instead. Natura-Beef point 003 «Letzte RAUS-Kontrolle», for instance, checks the same conditions as the FOAG section 12.20. Query `src/sparql/examples/04_conditions_checked_by_several_publishers.rq` lists these overlaps.

## Open points

- The bundles, their names and the merged descriptions were written with the help of language models and are not reviewed by inspectors or by the label organisations. Where source texts contradicted each other or the conditions, the description follows the source text. The names in French and Italian are not reviewed by a native speaker.
- The label checklists no longer mirror the checklists on Agricheck one to one; the mapping is kept through the identifiers of the source points.
- A few points carry many conditions because they span many species, area types or legal areas, e.g. «BTS, RAUS und GMF (gesetzliche Anforderungen)» (45), «Mindestabmessungen und Belegung von Ställen und Gehegen» (33), «ha angemeldet» (32) and «Eingriffe am Tier» (31).
- «Schlachtbetrieb - Infrastruktur» has 22 inspection points, slightly more than the 20 aimed at.

## Hierarchy of checklists

Checklists can be part of a broader checklist (`schema:isPartOf`), similar to the structure on Agricheck. There is deliberately no level above the top checklists (no «Direktzahlungen», no «Gesetzliche Minimalanforderungen»).

- **A checklist that fits in about 20 inspection points has no sub-checklists.** Since a topic is one point for all species and area types, the sub-checklists per species or type of the source systems are not kept there (BTS, RAUS, BFF, ÖLN, Sömmerung and others); the farm features of the conditions say what concerns a farm. Larger checklists keep one level of sub-checklists (e.g. «Tierschutz», «IP-Suisse»). The small programs of the direct payments (GMF, in-situ, Verzicht auf Pflanzenschutzmittel, Bodenfruchtbarkeit, Stickstoffeinsatz, Phasenfütterung) share one checklist, «Produktionssystem- und weitere Programmbeiträge», which names all their programs.
- **Small checklists are folded.** A checklist whose sub-checklists together have at most 20 inspection points holds these points itself, and the sub-checklists are dropped; this is the case for most sections of the label checklists on Agricheck. A sub-checklist with one or two points joins the general sub-checklist next to it («… Allgemeines», «Grundanforderungen»), if there is one. The identifiers of a folded checklist are kept on the checklist that took its points, with the former name as `schema:name`.
- Inspection points belong to the lowest checklist only, not to a broader checklist above it; all inspection points of a broader checklist are found with `?point schema:isPartOf+ ?broader`.
- A program (`eCH-0264:appliesTo`) is stated once, on the broadest checklist it applies to as a whole, and holds for all checklists below it. A checklist that replaced sub-checklists with programs of their own names all these programs (e.g. «Biodiversitätsförderflächen (BFF)» the programs of all area types).

## Identifiers

`schema:identifier` holds one `schema:PropertyValue` per identifier, with the source field as `schema:propertyID`:

| Case | Identifiers |
|---|---|
| One source point | The human-readable code (e.g. `Acontrol conjunctElementId` «11.01_2021, 01», `Agricheck code` «003») and the machine-generated key (`Acontrol versionStableId`, `Agricheck key`), as two property values. |
| Several source points merged | One property value per source point: the machine-generated key as `schema:value`, the human-readable code (incl. the animal category group) as `schema:name`. |

## How to record a checklist

| Property | Required | Content |
|---|---|---|
| `rdf:type` | yes | `eCH-0264:Checklist` |
| `schema:name` | yes | Name as in the source, in all available languages. |
| `schema:publisher` | yes | The organisation that publishes the checklist (`organization:…`). |
| `eCH-0264:appliesTo` | if a program exists | The program or programs (`program:…`) the checklist is used for. Checklists on statutory requirements (hygiene, animal welfare, water protection etc.) have none, as there are no programs for them. A checklist may check conditions that also apply to other programs; this property says where it is actually used. |
| `schema:identifier` | yes | See above. |
| `schema:isBasedOn` | no | The document the checklist is published in (`document:…`). |
| `schema:validFrom`, `schema:validThrough` | no | Inspection year or period of validity. |

## How to record an inspection point

| Property | Required | Content |
|---|---|---|
| `rdf:type` | yes | `eCH-0264:InspectionPoint` |
| `schema:name` | yes | Name as in the source, in all available languages. |
| `schema:isPartOf` | yes | The checklist (`checklist:…`). |
| `eCH-0264:checks` | yes | All conditions (`condition:…`) the inspection point checks. |
| `schema:identifier` | yes | See above. |
| `schema:position` | no | Order within the checklist. |
| `schema:description` | no | Explanation from the source. |

IRI: `https://agriculture.ld.admin.ch/inspections/inspection-point/{uuid}`, prefix `inspectionpoint:`; checklists `https://agriculture.ld.admin.ch/inspections/checklist/{uuid}`, prefix `checklist:`.
