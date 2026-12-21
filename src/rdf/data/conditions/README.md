# Conditions

This folder contains the conditions (German: _Anforderungen_, class `eCH-0264:Condition`).

A condition is a single requirement a farm has to meet. It is derived from one or more passages of a source text (ordinance, directive, label guideline) and applies to one or more programs, unless it follows from legislation that applies to everyone (see `appliesTo` below). Inspection points check conditions.

```mermaid
flowchart LR
  InspectionPoint["Inspection point"] -- checks --> Condition
  Condition -- appliesTo --> Program
  Condition -- concerns --> Feature["Farm feature"]
  Condition -- wasDerivedFrom --> Passage
```

## How to phrase a condition

A condition is a **verifiable statement about a target state**, like an acceptance criterion. If examined during an inspection, it is either **fulfilled or not fulfilled**, nothing in between.

### Statement, not instruction

The condition describes how things are when everything is in order. Use the **indicative present tense**, usually the stative passive (_Zustandspassiv_), with **no addressee**.

| Good                                                | Not like this                                        |
|:----------------------------------------------------|:-----------------------------------------------------|
| Die Futterbilanz ist für das Beitragsjahr erstellt. | Futterbilanz jährlich erstellen.                     |
| Die Futterbilanz ist für das Beitragsjahr erstellt. | Der Bewirtschafter muss eine Futterbilanz erstellen. |
| Die Futterbilanz ist für das Beitragsjahr erstellt. | Ist die Futterbilanz erstellt?                       |

### One fact per condition

Each condition checks exactly one thing. Where the source text combines two duties, create two conditions. _"Die Futterbilanz ist erstellt und sechs Jahre aufbewahrt"_ becomes:

> - _"Die Futterbilanz ist für das Beitragsjahr erstellt."_
> - _"Die abgeschlossenen Futterbilanzen der letzten sechs Jahre sind aufbewahrt."_

Bundling happens at the level of inspection points, not conditions.

### Measurable

Thresholds, deadlines, quantities and reference values belong in the condition itself: "mindestens 90 Prozent der Trockensubstanz", "während sechs Jahren", "höchstens 25 Dezitonnen TS pro Hektare". Vague terms such as "angemessen" or "ausreichend" are only kept if the source text gives nothing more precise.

### Understandable without context

The condition must be understandable without reading the passage. Resolve references such as "nach Absatz 1" or "gemäss Ziffer 1.1.3", or replace them with the term they refer to. Spell out abbreviations on first use within a condition, unless they are common in the domain (TS, GVE, ÖLN).

Conditions must be generally understandable for an average Swiss farmer.

### Conditions first

If a condition only applies in certain cases, state that case at the beginning of the sentence:

> - _"Im Berggebiet besteht die Jahresration zu mindestens 85 Prozent der TS aus Wiesen- und Weidefutter."_
> - _"Auf Betrieben, die nicht ausschliesslich betriebseigenes Wiesen- und Weidefutter verfüttern, ist die Futterbilanz für das Beitragsjahr erstellt."_

If the case does not apply to a farm, the condition is "not applicable" in the inspection.

### Prohibitions as a state

Prohibitions are also phrased as a state that can be fulfilled: _"Es wird kein Soja verfüttert."_, not _"Soja verfüttern ist verboten."_

### What is not a condition

- **Definitions**, e.g. "Als Wiesen- und Weidefutter gilt [...]". They clarify terms and are listed as passages of the conditions that use the term.
- **Rules addressed to authorities or inspection bodies**, e.g. "Die abgeschlossene Futterbilanz ist im Rahmen der Kontrolle der Suisse-Bilanz zu überprüfen." A condition for the farm may follow from them, e.g. "Die Angaben in der Futterbilanz stimmen mit jenen in der Suisse-Bilanz überein."
- **Rules for calculating payments**, e.g. "Der Beitrag wird pro Hektare Grünfläche ausgerichtet."

## Reuse conditions

A fact is recorded as a condition exactly once, however many programs, animal categories, source texts and inspection points refer to it. Before adding a condition, search the existing files for the same fact.

- **Several programs**: one condition lists all programs in `eCH-0264:appliesTo`. Example: the summer pasture days of RAUS apply to cattle, horses, goats and sheep alike, so the condition applies to all four RAUS programs.
- **Inherited programs**: a program that requires another program (`dcterms:requires`) inherits its conditions. Natura-Beef requires RAUS and GMF, so their conditions are not repeated for Natura-Beef.
- **Several source texts**: if a label regulation restates a legal requirement, the existing condition gets the label passage as an additional `prov:wasDerivedFrom`. A new condition is only created if the label is stricter, e.g. a daily half-day pasture instead of 26 pasture days per month.
- **Animal categories**: do not create one condition per animal category. If a condition only applies to some categories, say so at the beginning of the sentence (rule "Conditions first"); if it applies to all animals of the program, write "jedes Tier".
- **Wording**: phrase conditions so that they hold outside the program they were first written for. Avoid program names and program-specific terms where the fact is general ("Den Tieren steht permanent sauberes Trinkwasser zur Verfügung", not "Natura-Beef-Tiere haben Trinkwasser").

Alternatives between conditions ("either pasture days or permanent access to an exercise area") are not modelled yet. Until then, the alternative is named in `schema:description` of both conditions.

## How to record a condition

| Property | Required | Content |
|---|---|---|
| `rdf:type` | yes | `eCH-0264:Condition` |
| `schema:name` | yes | The statement, following the rules above, at least in German (`@de`). One sentence ending with a full stop. |
| `prov:wasDerivedFrom` | yes | One or more passages (`passage:…`) the condition follows from, including the definitions it relies on. |
| `eCH-0264:appliesTo` | yes, with one exception | The program or programs (`program:…`) the condition applies to. Programs that require this program inherit the condition via `dcterms:requires` and are not listed. Exception: conditions from legislation that applies to everyone regardless of a program (e.g. animal protection, animal health, veterinary medicines, food hygiene, slaughter, water protection) have no `appliesTo`; who is concerned is recorded with `concerns`. |
| `eCH-0264:concerns` | yes, if there is no program | The farm features a farm must have for the condition to be relevant to it: values of the lists in `../farm_features/` or cultivation types of eCH-0265 (`cultivationtype:…`). See "Farm features" below. |
| `schema:description` | no | Explanation, if the statement needs interpretation. |

IRI: `https://agriculture.ld.admin.ch/inspections/condition/{uuid}`, prefix `condition:`. The UUID carries no meaning. A condition keeps its IRI as long as the fact it describes stays the same, even if its wording is improved.

Passages are generated by the pipeline: federal acts by `src/python/pipeline/fedlex_passages.py` (IRI: UUIDv5 of the version and the Akoma Ntoso `eId`), PDF documents of private organisations by `src/python/pipeline/pdf_passages.py` (IRI: UUIDv5 of the document and the section number, e.g. `2.4.f` or `Teil II/2.2.4`). Passage IRIs stay stable as long as the version and the numbering stay the same.

### Example

```turtle
condition:2ec08e01-78bd-5197-8aa0-4f7488146d17 a eCH-0264:Condition ;
    schema:name "Auf Betrieben, die nicht ausschliesslich betriebseigenes Wiesen- und Weidefutter verfüttern, ist die Futterbilanz für das Beitragsjahr erstellt."@de ;
    prov:wasDerivedFrom passage:65e43834-f595-54d0-adaa-18a67bc484cc ,   # Anhang 5 Ziff. 3.1 DZV
        passage:7428bcfc-1321-5fc7-ae9b-63075f0f7486 ;                   # Anhang 5 Ziff. 3.4 DZV
    eCH-0264:appliesTo program:2d53c282-a809-5af4-82db-f989aada3014 .    # GMF

condition:17d6a6c5-9d0d-5c04-a9c1-3a4d5e0e3b52 a eCH-0264:Condition ;
    schema:name "Angebunden gehaltene Rinder bleiben höchstens zwei Wochen ohne Auslauf."@de ;
    prov:wasDerivedFrom passage:… ;
    eCH-0264:concerns animalgroup:Cattle ,
        housing:Tethered .
```

## Farm features

A program says which conditions a farm has signed up for. The farm features say which of them, and which of the conditions without a program, concern the farm at all: a farm without pigs does not need the conditions on pig keeping. `eCH-0264:concerns` points from a condition to the features a farm must have for the condition to be relevant.

### How to read the values

- **Same list**: several values mean "any of them". `animalgroup:Pigs`, `animalgroup:Poultry` = farms that keep pigs or poultry. Animal groups and animal categories count as one list, zones and regions as one list, all cultivation types as one list.
- **Different lists**: all must hold. `animalgroup:Cattle`, `housing:Tethered` = farms that keep cattle and tether animals.
- **No value of a list**: no restriction in that respect.
- **Hierarchy**: a value covers everything below it. `animalgroup:Animals` covers every animal group, `animalgroup:Livestock` every group of farm animals, `animalgroup:Pigs` every pig category, `region:02` its zones, `cultivationtype:1` «Ackerfläche» every arable crop.
- **Program**: `appliesTo` and `concerns` combine with "and". A Bio Suisse condition that concerns pigs is for Bio Suisse farms that keep pigs.

The features are a filter, not a legal scope. The filter may show a condition too many, never one too few; whether a shown condition really applies is decided by its text.

| Not expressed | Example | What is recorded |
|:---|:---|:---|
| Exceptions | "Rinder, ausser Kälber" | `animalgroup:Cattle` |
| Either-or across lists | "in Schlachtbetrieben oder beim Tiertransport" | Neither value; a more general value that holds for both, or none |
| Paired combinations | "Schweine im Freiland, Rinder angebunden" | Only the list that applies to all |
| Thresholds | "ab 10 GVE", "über 400 Liter" | Nothing |

### How to choose the values

1. Record what a farm must **be, have or do** for the condition to be relevant, not everything the sentence mentions.
2. Use the **most general value that is still true**: "Bei Schweinen" is `animalgroup:Pigs`, not the pig categories. Use an animal category only if the condition is specific to it and the category fits cleanly (Milchkühe, Zuchtsauen, Legehennen). Never combine a value with a value above it.
3. Do not repeat what the **program** already says. A condition with programs gets a feature only if the feature is narrower than every program it applies to. The general conditions of a program ("Eine Buchhaltung wird geführt.") have no feature.
4. A condition **without a program** has at least one feature. Order of preference: animal, crop, activity, housing system, operation type, and as a last resort the farm types it can concern.
5. When in doubt, choose the **more general** value. A missing restriction costs the farmer a line; a wrong one hides a duty.
6. "Any farm that grows crops" is `cultivationtype:464` «Landwirtschaftliche Nutzfläche» together with `cultivationtype:7` «Geschützter Anbau», because protected cultivation is not below the agricultural area in eCH-0265. Look up cultivation types in the eCH-0265 graph; do not guess a number.
7. If no value fits, do not bend an existing one. Propose a new value for the list in `../farm_features/` if about five or more conditions need it.

## Review checklist

- [ ] Can the condition be answered unambiguously with "fulfilled" or "not fulfilled" during an inspection?
- [ ] Is it a statement in the present tense, without _"muss"_, _"soll"_ and without an addressee?
- [ ] Does it contain exactly one fact?
- [ ] Are numbers, deadlines and reference values in the text?
- [ ] Is it understandable without reading the passage?
- [ ] Is a limiting case stated at the beginning of the sentence?
- [ ] Does it reference all passages it follows from and at least one program (unless it follows from legislation that applies to everyone)?
- [ ] Does it have a program or at least one farm feature, and are the features no narrower than the text?
