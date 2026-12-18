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

Source systems repeat inspection points for technical reasons. The Acontrol master list 2026 has 2896 points in 143 rubrics; most repetitions differ only in the animal category or the suggested sanction. Here they are recorded once, 850 inspection points in total:

- Within a rubric family, points with the **same name** are one inspection point if **all their descriptions are nearly the same** (similarity of at least 0.85 between every pair) and contain **the same numbers**. Different thresholds, areas or ages are different requirements and stay separate.
- If one description contains the others, it is used. Otherwise the descriptions were merged by hand, or kept apart when they differ in content after all.
- An inspection point that occurs in several rubrics belongs to all their checklists (`schema:isPartOf`).
- Suggested sanctions, possible defects and focus points are not taken over yet.
- All source points are kept as identifiers, so results from Acontrol can still be mapped.

An inspection point is a guide for the inspector: it bundles conditions that one person can check at one time in one place. It carries no requirement of its own. Three rules follow from this:

- **Same conditions, one point.** Two inspection points of the same checklist that check exactly the same conditions are one inspection point. If their names differ, the merged point gets a name that covers both («Temperaturkontrolle Kühlraum, Tiefkühlraum», «Aufzeichnungen Pflanzenschutz vollständig (Ort, Datum, Mittel, Aufwandmenge)»), their descriptions are joined, and all source identifiers are kept.
- **No foreign conditions.** An inspection point that belongs to several checklists checks in each of them only the conditions that concern that checklist. Where a shared point also checked conditions of another program or animal group, it is split: «Auslauffläche entspricht den allgemeinen Anforderungen und den Mindestmassen» is one point per RAUS rubric, each with the minimum areas of its own species.
- **No more than about 20 points per checklist.** A checklist is what is inspected in one go. Larger checklists should be bundled further; 12 still are (see "Open points").

Inspection points of different publishers that check the same facts are not merged: they belong to different checklists. They point to the **same conditions** instead. Natura-Beef point 003 «Letzte RAUS-Kontrolle», for instance, checks the same conditions as the FOAG section 12.20. Query `src/sparql/examples/04_conditions_checked_by_several_publishers.rq` lists these overlaps.

## Open points

- 12 checklists have more than 20 inspection points: «Tierärztliche Privatapotheke» (55), «Schlachtbetrieb - Infrastruktur» (53), «Schlachtbetrieb - Prozesse» (52), «IP SUISSE GEMÜSE» (47), «QM Schweizer Fleisch: Allgemein» (42), «IPS LEGEHENNEN» (37), «TNP» (30), «IPS ZUCHTSCHWEINE» (26), «Schlachtbetrieb - Selbstkontrolle» (24), IP-Suisse «Gemüse» (23), «Bio Tierhaltung - allgemein» (22) and the laying hen checklist of Bio Suisse (21). Bundling them needs new point names and a decision on which conditions belong together.
- 181 inspection points check no condition (collective points and data fields of the source systems).
- The names of merged points in French and Italian were written for this dataset and are not reviewed by a native speaker.

## Hierarchy of checklists

Checklists can be part of a broader checklist (`schema:isPartOf`), similar to the structure on Agricheck. There is one level of broader checklists above the Acontrol rubrics, for topics that belong together: e.g. «Ökologischer Leistungsnachweis (ÖLN)» above the 13 ÖLN rubrics, «Biologische Landwirtschaft», «BTS», «RAUS», «Biodiversitätsförderflächen (BFF)», «Sömmerung», «Tierschutz». There is deliberately no level above that (no «Direktzahlungen», no «Gesetzliche Minimalanforderungen»), and no level below the rubrics (the animal categories of a rubric are kept in the identifiers of the inspection points).

- **Small checklists are folded.** A checklist whose sub-checklists together have at most 20 inspection points holds these points itself, and the sub-checklists are dropped; this is the case for most sections of the label checklists on Agricheck. A sub-checklist with one or two points joins the general sub-checklist next to it («… Allgemeines», «Grundanforderungen»), if there is one. Sub-checklists with their own program are never folded (e.g. «RAUS Wildtiere»). The identifiers of a folded checklist are kept on the checklist that took its points, with the former name as `schema:name`.
- Inspection points belong to the lowest checklist only, not to a broader checklist above it; all inspection points of a broader checklist are found with `?point schema:isPartOf+ ?broader`.
- A program (`eCH-0264:appliesTo`) is stated once, on the broadest checklist it applies to as a whole, and holds for all checklists below it. A rubric states its own program only if it is narrower, e.g. «RAUS Rindvieh» under «RAUS».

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
