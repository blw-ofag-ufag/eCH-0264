# Farm features

This folder contains the code lists that describe a farm or another inspected operation (German: _Betriebsmerkmale_).

With them, conditions and inspection points can be narrowed down to the ones that concern a farm: what kind of operation it is, which animals it keeps, where it lies, what it does and how it keeps its animals. Together with the programs (`../programs.ttl`) and the crops (see below), they are the basis for filtering. The lists are the subject of issue #61; linking conditions to them is issue #62.

## Files

There is one file per list.

| File                    | List                      | German name              | Values | Origin       |
|:------------------------|:--------------------------|:-------------------------|-------:|:-------------|
| `farm_types.ttl`        | `codelist:FarmType`       | Betriebsform             |     15 | AGIS codes   |
| `operation_types.ttl`   | `codelist:OperationType`  | Weitere Betriebsart      |      5 | own values   |
| `animal_groups.ttl`     | `codelist:AnimalGroup`    | Tiergruppe               |     17 | own values   |
| `animal_categories.ttl` | `codelist:AnimalCategory` | Tierkategorie            |     69 | AGIS codes   |
| `zones.ttl`             | `codelist:Zone`           | Landwirtschaftliche Zone |      7 | AGIS codes   |
| `regions.ttl`           | `codelist:Region`         | Gebiet                   |      3 | AGIS codes   |
| `activities.ttl`        | `codelist:Activity`       | Tätigkeit                |     10 | own values   |
| `housing_systems.ttl`   | `codelist:HousingSystem`  | Haltungsform             |      6 | own values   |

## Structure of a list

A list is a `schema:CategoryCodeSet`, its values are `schema:CategoryCode` instances with a code value, a name and a description. Every list has its own namespace (`farmtype:`, `animalcategory:`, …; see `src/rdf/prefixes.ttl`).

- A value of an AGIS list is named by the code of its source (`farmtype:05`, `animalcategory:1110`).
- A value of an own list has an English name in PascalCase (`animalgroup:Cattle`, `activity:MilkProduction`).
- Names and descriptions are in German. French and Italian names are given where the source has them.

A value can carry three more statements:

| Property          | Meaning                                                          | Used in                                  |
|:------------------|:-----------------------------------------------------------------|:-----------------------------------------|
| `skos:broader`    | The animal group of an animal category, the top value of an animal group, the region of a zone | `animal_categories.ttl`, `animal_groups.ttl`, `zones.ttl` |
| `skos:exactMatch` | The same value in a list of another eCH standard                 | `farm_types.ttl` (eCH-0309)              |
| `skos:closeMatch` | A similar value with a different extent in another eCH standard  | `animal_groups.ttl` (eCH-0309)           |

```mermaid
flowchart LR
  AnimalCategory["Animal category"] -- broader --> AnimalGroup["Animal group"]
  AnimalGroup -- broader --> Livestock["animalgroup:Livestock"]
  Livestock -- broader --> Animals["animalgroup:Animals"]
  Zone -- broader --> Region
```

Every animal category has exactly one group and every zone exactly one region. All animal groups lie below the top value `animalgroup:Animals` «Tiere», which stands for keeping animals of any kind. The groups of farm animals lie below `animalgroup:Livestock` «Nutztiere» first; pets, wild animals and other animals lie directly below «Tiere».

## How conditions use the lists

A condition points to the features a farm must have for the condition to be relevant, with `eCH-0264:concerns` (see `../conditions/README.md`). A value covers everything below it: a condition that concerns `animalgroup:Animals` concerns every animal keeper, one that concerns a group concerns all its categories, and one that concerns a region concerns all its zones. Crops are referenced the same way with the cultivation types of eCH-0265 (see "Crops").

## Sources

| Lists                    | Source                                                                                                                        |
|:-------------------------|:------------------------------------------------------------------------------------------------------------------------------|
| Farm type, zone, region  | AGIS «Merkmalskatalog und Verwaltungsregeln – Betriebsdaten (Registerdaten)», version 1.100 of 28.10.2026, survey year 2027 (elements `farmType`, `zone`, `area`). German and French names; the catalogue has no Italian. |
| Animal category          | AGIS constants of the contribution calculation service (animal matrix), version 2027-00. German, French and Italian names as in the source, including its spelling. |
| Legal definitions        | Landwirtschaftliche Begriffsverordnung (LBV, SR 910.91), version of 1.7.2026; Landwirtschaftliche Zonen-Verordnung (SR 912.1). |

The AGIS lists are revised every year for the next survey year. They were transcribed once and are maintained by hand; nothing reads the source documents automatically. Where a description cites no article, it is our own wording and not a legal definition.

## Notes on the lists

**Farm types.** The Tierhaltungstyp of eCH-0309 uses the same codes without leading zero and has no value for 16 and 17. Its values are written as full IRIs, because the prefix `farmtype:` is ours here.

**Operation types.** Operations that conditions of the statutory minimum requirements address, but that have no AGIS farm type. Slaughterhouses, animal clinics, livestock dealers and markets are farm types.

**Animal groups.** AGIS has no groups, only a flag per category for the contribution calculation. The assignment of the categories follows these flags, with these differences: «andere Raufutter verzehrende Nutztiere» are split into camelids and game in enclosures; rabbits and bees are groups of their own; Wollschweine and Mini-Pigs are pigs, Zierenten poultry, Hundezucht pets. Ostriches and emus are poultry as in AGIS, although animal protection law treats them as wild animals. Fish, insects and most pets have no AGIS animal category. The species of eCH-0309 are narrower than the groups (e.g. poultry without ostriches), hence `skos:closeMatch`.

**Upper animal values.** `animalgroup:Animals` and `animalgroup:Livestock` are not groups a farm chooses, but levels above them: general rules of animal protection concern «Tiere», rules for food-producing animals (veterinary medicines, feed) concern «Nutztiere». `animalgroup:WildAnimals` «Wildtiere» stands for wild animals that are not kept as livestock (zoos, private keeping); general rules for wild animals also name game in enclosures and ratites, which are wild animals in animal protection law.

**Animal categories.** The description gives the factor for converting the animals of a category into livestock units (GVE). Categories without a factor count no livestock units.

**Zones and regions.** Talgebiet = Talzone and Hügelzone, Berggebiet = Bergzonen I to IV.

**Housing systems.** A farm can have several. Whether a farm takes part in BTS or RAUS is a program, not a housing system.

**Values added while linking the conditions (issue #62).** `animalgroup:Animals`, `animalgroup:Livestock`, `animalgroup:WildAnimals`, `activity:PlantProtection`, `activity:ManureHandling`, `activity:AnimalEvents` and `operationtype:InseminationStation`. Each was needed by at least five conditions that no existing value described.

## Own lists

The own lists (operation types, animal groups, activities, housing systems) are a first proposal for the working group. A value is recorded only if about five or more conditions depend on it and it does not follow from another feature: egg production follows from keeping laying hens and is therefore not an activity.

## Crops

There is deliberately no list of crops. Crops and area categories are the cultivation types of eCH-0265 (`cultivationtype:`, graph `https://lindas.admin.ch/foag/ech/0265/2`), for example `cultivationtype:4` «Reben», `cultivationtype:5` «Obstanlagen», `cultivationtype:14` «Getreide», `cultivationtype:21` «Dauergrünfläche», `cultivationtype:22` «Gemüsebau» and `cultivationtype:910` «Offene Ackerfläche». They form a hierarchy (`rdfs:subClassOf`), and the AGIS crop codes of a farm are mapped to them there.

## Deliberately not recorded

- AGIS farm types 08 (in the schema, but without a name in the catalogue) and 99 «Nicht zugeteilt»; zones 77 and 79 (areas abroad) and 99.
- Legal form of the operator: no condition depends on it.
- Farm size (livestock units, hectares, number of animals): thresholds are numbers in the condition text, not codes.
- Status of a participation (e.g. conversion to organic farming): belongs to the participation of a farm in a program.
- Canton: cantonal programs are not recorded.
- Contribution categories of Art. 73 DZV (RIN1, SCH2 etc.): they follow from the AGIS animal category.
- Details of aquaculture (species, production form) and of fruit growing (varieties).
- Parallel production and wild collection in organic farming: fewer than five conditions depend on them.
