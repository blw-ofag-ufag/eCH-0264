# Inspection points

This folder contains checklists (`eCH-0264:Checklist`) and their inspection points (`eCH-0264:InspectionPoint`): one Turtle file per checklist, named after its source system and identifier, e.g. `acontrol_12_20_2026.ttl` for the Acontrol inspection section 12.20 or `agricheck_natura_beef.ttl` for the Natura-Beef checklist on Agricheck.

An inspection point does not define requirements itself. It checks one or more conditions (`eCH-0264:checks`), which are defined in `../conditions/`.

```mermaid
flowchart LR
  InspectionPoint["Inspection point"] -- isPartOf --> Checklist
  InspectionPoint -- checks --> Condition
  Checklist -- publisher --> Organization
  Checklist -- isBasedOn --> Document
```

## No repetition

Source systems sometimes repeat the same inspection point for technical reasons. Acontrol, for instance, lists the five or six RAUS inspection points once for each of the nine cattle categories (52 points in section 12.20). Here, each inspection point is recorded **once**:

- The animal categories it covers follow from the conditions it checks.
- All source points are kept as identifiers, so results from the source system can still be mapped.
- Possible defects are merged across the source points.

Inspection points of different publishers that check the same facts are not merged: they belong to different checklists. They point to the **same conditions** instead. Natura-Beef point 003 «Letzte RAUS-Kontrolle», for instance, checks the same conditions as the FOAG section 12.20. Query `src/sparql/examples/04_conditions_checked_by_several_publishers.rq` lists these overlaps.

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
| `eCH-0264:appliesTo` | yes | The program or programs (`program:…`) the checklist is used for. A checklist may check conditions that also apply to other programs; this property says where it is actually used. |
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
| `eCH-0264:focusPoint` | no | `true` if the point is a focus point in Acontrol. |
| `eCH-0264:possibleDefect` | no | Possible defects as in the source, without «Anderer Mangel». |

IRI: `https://agriculture.ld.admin.ch/inspections/inspection-point/{uuid}`, prefix `inspectionpoint:`; checklists `https://agriculture.ld.admin.ch/inspections/checklist/{uuid}`, prefix `checklist:`.
