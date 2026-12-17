# Inspection points

This folder contains checklists (`eCH-0264:Checklist`) and their inspection points (`eCH-0264:InspectionPoint`):

| File | Content | Origin |
|---|---|---|
| `acontrol_NN_<topic>.ttl` | FOAG Acontrol master list 2026: one file per rubric family (first two digits of the rubric, e.g. `acontrol_03_tierschutz.ttl`). Each rubric is a checklist. 910 inspection points. | derived once from the master list 2026 (see [No repetition](#no-repetition)) |
| `agricheck_bio_suisse.ttl` | Bio Suisse (Knospe), 193 inspection points | imported once from Agricheck/LINDAS |
| `agricheck_ip_suisse.ttl` | IP-SUISSE, 529 inspection points | imported once from Agricheck/LINDAS |
| `agricheck_natura_beef.ttl` | Natura-Beef / Natura-Veal of Mutterkuh Schweiz, 20 inspection points | imported once from Agricheck/LINDAS |
| `agricheck_qm_schweizer_fleisch.ttl` | QM-Schweizer Fleisch, 69 inspection points | imported once from Agricheck/LINDAS |
| `agricheck_suisse_garantie.ttl` | Suisse Garantie, 53 inspection points | imported once from Agricheck/LINDAS |
| `agricheck_swissgap.ttl` | SwissGAP, 184 inspection points | imported once from Agricheck/LINDAS |

All files are tracked in git and maintained by hand from now on; nothing in `src/` is written automatically. The one-off scripts that derived them are not part of the repository:

- **Acontrol:** derived from the master list 2026; repeated points were merged as described below.
- **Agricheck:** imported from the LINDAS graph `https://lindas.admin.ch/foag/inspections`. Agricheck groups become checklists (`schema:isPartOf`). IRIs are UUIDv5 values of `checklist/agricheck/<key>` and `inspection-point/agricheck/<key>`, so a new import yields the same IRIs. Deviations from Agricheck are noted in the file header (e.g. the swapped names of two IP-SUISSE groups, reported as blw-ofag-ufag/agricheck#67).

Links from inspection points to conditions (`eCH-0264:checks`) are added by hand, directly to the inspection points.

An inspection point does not define requirements itself. It checks one or more conditions (`eCH-0264:checks`), which are defined in `../conditions/`.

```mermaid
flowchart LR
  InspectionPoint["Inspection point"] -- isPartOf --> Checklist
  InspectionPoint -- checks --> Condition
  Checklist -- publisher --> Organization
  Checklist -- isBasedOn --> Document
```

## No repetition

Source systems repeat inspection points for technical reasons. The Acontrol master list 2026 has 2896 points in 143 rubrics; most repetitions differ only in the animal category or the suggested sanction. Here they are recorded once, 910 inspection points in total:

- Within a rubric family, points with the **same name** are one inspection point if **all their descriptions are nearly the same** (similarity of at least 0.85 between every pair) and contain **the same numbers**. Different thresholds, areas or ages are different requirements and stay separate.
- If one description contains the others, it is used. Otherwise the descriptions were merged by hand, or kept apart when they differ in content after all.
- An inspection point that occurs in several rubrics belongs to all their checklists (`schema:isPartOf`).
- Suggested sanctions, possible defects and focus points are not taken over yet.
- All source points are kept as identifiers, so results from Acontrol can still be mapped.

Inspection points of different publishers that check the same facts are not merged: they belong to different checklists. They point to the **same conditions** instead. Natura-Beef point 003 «Letzte RAUS-Kontrolle», for instance, checks the same conditions as the FOAG section 12.20. Query `src/sparql/examples/04_conditions_checked_by_several_publishers.rq` lists these overlaps.

## Hierarchy of checklists

Checklists can be part of a broader checklist (`schema:isPartOf`), similar to the structure on Agricheck. There is one level of broader checklists above the Acontrol rubrics, for topics that belong together: e.g. «Ökologischer Leistungsnachweis (ÖLN)» above the 13 ÖLN rubrics, «Biologische Landwirtschaft», «BTS», «RAUS», «Biodiversitätsförderflächen (BFF)», «Sömmerung», «Tierschutz». There is deliberately no level above that (no «Direktzahlungen», no «Gesetzliche Minimalanforderungen»), and no level below the rubrics (the animal categories of a rubric are kept in the identifiers of the inspection points).

- Inspection points belong to the rubric only, not to the broader checklist; all inspection points of a broader checklist are found with `?point schema:isPartOf+ ?broader`.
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
