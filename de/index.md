# Landwirtschaftliche Kontrolldaten
eCH Fachgruppe AgriFood
2026-10-07

- [<span class="toc-section-number">1</span>
  Einleitung](#sec-introduction)
  - [<span class="toc-section-number">1.1</span> Status](#sec-status)
  - [<span class="toc-section-number">1.2</span> Zielbild der
    Arbeitsgruppe](#sec-target-picture)
  - [<span class="toc-section-number">1.3</span>
    Ausgangslage](#sec-limitations)
- [<span class="toc-section-number">2</span> Fachglossar
  Kontrollwesen](#sec-glossary)
  - [<span class="toc-section-number">2.1</span> Aufbau des
    Glossars](#sec-glossary-structure)
  - [<span class="toc-section-number">2.2</span> Grundsätze der
    Terminologiearbeit](#sec-glossary-principles)
  - [<span class="toc-section-number">2.3</span>
    Governance](#sec-governance)
- [<span class="toc-section-number">3</span>
  Datenmodell](#sec-data-model)
- [<span class="toc-section-number">4</span>
  Haftungsausschluss](#sec-disclaimer)
- [<span class="toc-section-number">5</span>
  Urheberrechte](#sec-copyrights)
- [Anhang A - Referenzen](#sec-appendix-a)
- [Anhang B - Mitwirkung und Prüfung](#sec-appendix-b)
- [Anhang C - Abkürzungen und Glossar](#sec-appendix-c)
- [Anhang D - Änderungen gegenüber der Vorversion](#sec-appendix-d)
- [Anhang E - Abbildungsverzeichnis](#sec-appendix-e)
- [Anhang F - Tabellenverzeichnis](#sec-appendix-f)

# Hinweis

Im vorliegenden Dokument wird bei der Bezeichnung von Personen eine
geschlechtsneutrale Formulierung verwendet. Basis bildet der Leitfaden
der Bundeskanzlei. Je nach Situation kommen Paarformen (Bürgerinnen und
Bürger), geschlechtsabstrakte Formen (versicherte Person),
geschlechtsneutrale Formen (Versicherte) oder Umschreibungen ohne
Personenbezug zum Einsatz. Das generische Maskulin (Bürger) ist nicht
zulässig. Vollformen werden in fortlaufenden Texten verwendet, also in
Texten, die aus ausformulierten Sätzen bestehen. In verknappten
Textpassagen, namentlich in Tabellen, können Kurzformen verwendet
werden. Dabei wird die Kurzform mit Schrägstrich, aber ohne
Auslassungsstrich verwendet (Referent/in). Genderstern und ähnliche
Schreibweisen werden nicht verwendet.

# Einleitung

Die Weiterverwendung von Daten ist ein zentraler Bestandteil der
digitalen Transformation des Schweizer Agrar- und Ernährungssektors. Im
landwirtschaftlichen Kontrollwesen werden Daten in Form von Resultaten
und Eigenschaften von Kontrollen erhoben. Diese Daten dienen in erster
Linie der Oberaufsicht über den rechtskonformen Vollzug in den Kantonen
und der Festlegung risikobasierter Kontrollen. Zudem dienen sie der
Berichterstattung, der Unterstützung privatrechtlicher Kontrollen und
der Weiterentwicklung der Agrarpolitik.

## Status

In Arbeit: Der Gebrauch ist nur innerhalb der Fachgruppe,
beziehungsweise im Expertenausschuss zugelassen.

## Zielbild der Arbeitsgruppe

Der Aktionsplan Kontrollen auf Landwirtschaftsbetrieben hat ein klares
übergeordnetes Ziel: Die administrative Belastung der Landwirtinnen und
Landwirte durch Kontrollen soll sinken, konkret auf höchstens eine
Grund- oder Standardkontrolle pro Jahr und Betrieb \[BLW25\]. Dies kann
nur gelingen, wenn Doppelspurigkeiten zwischen öffentlich-rechtlichen
Kontrollen (Bund und Kantone) und privatrechtlichen Kontrollen (Labels
wie Bio Suisse, IP-Suisse oder SwissGAP) vermieden werden.

Damit eine Organisation auf eine eigene Kontrolle verzichten kann, muss
sie die Kontrollergebnisse einer anderen Organisation anerkennen und
nutzen können. Das funktioniert heute nicht reibungslos, weil die
Akteure unterschiedliche «Sprachen» sprechen – fachlich (Begriffe) und
technisch (Datenstrukturen).

Die eCH-Arbeitsgruppe Landwirtschaftliche Kontrolldaten kümmert sich
deshalb um die semantische und technische Interoperabilität von
Kontrolldaten. Sie erarbeitet das Wörterbuch (Fachglossar), die
Grammatik (Geschäftsobjekte), konkrete Anwendungen (Anwendungsfälle),
darauf basierend ein konzeptuelles und ein logisches Datenmodell und
eine Struktur für die langfristige Pflege (Governance). Die
Arbeitsgruppe hat sich am 4. März 2026 auf folgendes Hauptziel geeinigt:

> Das Ziel ist, Kontrolldaten auszutauschen und als Folge dessen auf
> Kontrollen verzichten zu können. Weiter soll für alle Beteiligten
> transparent sein, was genau kontrolliert wird und was die
> Anforderungen sind.

## Ausgangslage

Daten aus öffentlich-rechtlichen Kontrollen fliessen heute im System
Acontrol zusammen und sind mit Einwilligung der Bewirtschafterinnen und
Bewirtschafter über agridata.ch verfügbar. Sie enthalten keine
Stammdaten von Betrieben und Personen, sondern verweisen über
Identifikatoren darauf. Ihre Weiterverwendung ist aber eingeschränkt:

- **Uneinheitliche Begriffe.** Die Begriffe in den Kontrollpunkten sind
  nicht einheitlich definiert. Das erschwert die Interpretation der
  Kontrolldaten.
- **Nicht erkennbar, was kontrolliert wurde.** Fehlt ein Ergebnis, gilt
  ein Kontrollpunkt als «ohne Mangel». Es ist deshalb nicht erkennbar,
  welche Kontrollpunkte tatsächlich kontrolliert wurden.
- **Unklarer Bezug zu den Anforderungen.** Manche Kontrollpunkte fassen
  viele Anforderungen zusammen. Label-Organisationen können dann nicht
  beurteilen, ob ihre spezifischen Anforderungen geprüft wurden.
- **Fehlende Angaben.** Massnahmen, die Qualifikation der
  Kontrollperson, die Art der Erhebung und Nachweise wie Fotos fehlen in
  den heutigen Kontrolldaten.

Das Kontrollwesen, die Datenflüsse, die Akteure und ihre Anwendungsfälle
sind im [Wiki des
Projekts](https://github.com/blw-ofag-ufag/eCH-0264/wiki) ausführlicher
beschrieben.

# Fachglossar Kontrollwesen

Das Fachglossar Kontrollwesen definiert die für das landwirtschaftliche
Kontrollwesen relevanten Begriffe und ihre Beziehungen. Es dient als
*Single Source of Truth* für Begriffsdefinitionen und bildet die
Grundlage für das künftige logische Datenmodell
(<a href="#sec-data-model" class="quarto-xref">Kapitel 3</a>). Das
Glossar wird vom BLW gepflegt und kann aufgrund der Bedürfnisse des
Sektors erweitert und angepasst werden.

Die vollständige Liste der Begriffe findet sich in [Anhang
C](#sec-appendix-c).

## Aufbau des Glossars

Das Glossar ist wie in eCH-0265 als SKOS-Konzeptschema modelliert
\[MiBe09\]. Jeder Begriff ist ein `skos:Concept` mit einer dauerhaften
IRI im Namensraum `https://agriculture.ld.admin.ch/eCH-0264/1/term/` und
hat:

- eine Benennung (`schema:name`), wo verfügbar auch auf Französisch und
  Italienisch,
- Synonyme und Abkürzungen (`schema:alternateName`),
- eine Definition (`schema:description`),
- Anmerkungen und Kontextinformationen (`skos:scopeNote`),
- eine Quellenangabe (`schema:citation`), bei Rechtsbegriffen die
  Fundstelle auf fedlex.admin.ch,
- Beziehungen zu Ober-, Unter- und verwandten Begriffen (`skos:broader`,
  `skos:related`).

Die Begriffe sind in thematische Sammlungen (`skos:Collection`)
gegliedert: Akteure und Rollen; Kontrollobjekte und Identifikatoren;
Regelwerke, Programme und Anforderungen; Kontrollpunkte; Kontrolle und
Kontrollergebnis; Mängel, Massnahmen und Zertifizierung; Datenaustausch
und Systeme.

## Grundsätze der Terminologiearbeit

Die Definitionen folgen den Grundsätzen der Terminologiearbeit gemäss
ISO 704 und eCH-0128 \[eCH-0128\]:

- Wo vertrauenswürdige Definitionen bestehen, insbesondere in der
  Landwirtschaftlichen Begriffsverordnung \[LBV\] und der VKKL \[VKKL\],
  werden diese sinngemäss übernommen und mit ihrer Fundstelle angegeben.
- Definitionen nennen einen Oberbegriff und die abgrenzenden Merkmale;
  Aufzählungen von Unterarten sind abschliessend.
- Zirkelbezüge und Negativdefinitionen werden vermieden.
- Begriffe derselben Familie werden nach demselben Prinzip definiert.
- Informationen, die für das Verständnis wichtig, aber nicht Teil der
  Definition sind, stehen in den Anmerkungen.

Wo im Material für denselben Sachverhalt unterschiedliche Begriffe
verwendet werden, legt das Glossar eine Vorzugsbenennung fest und führt
die übrigen als Synonyme, zum Beispiel «Mangel» mit den Synonymen
«Abweichung» und «Nichtkonformität». Uneinheitlich verwendete Begriffe
wie «Teilbetrieb» werden mit einer Anmerkung auf die rechtlich
definierten Begriffe verwiesen.

## Governance

Damit das Glossar verlässlich bleibt, wird folgende Governance
umgesetzt:

- **Verantwortung:** Das BLW pflegt das Glossar im Rahmen der
  eCH-Fachgruppe AgriFood. Fachliche Entscheide werden in der
  Arbeitsgruppe Landwirtschaftliche Kontrolldaten vorbereitet.
- **Änderungsprozess:** Änderungsanträge werden als GitHub-Issue oder
  über <agridata.ch@blw.admin.ch> eingereicht, in der Arbeitsgruppe
  besprochen und als Pull Request umgesetzt. Automatisierte Tests
  stellen sicher, dass das Glossar konsistent bleibt.
- **Versionierung:** Das Glossar wird nach Semantic Versioning
  versioniert. Nur eine inkompatible Änderung erhöht die Hauptversion
  und damit den Namensraum
  (`https://agriculture.ld.admin.ch/eCH-0264/1/`).
- **Jahreszyklus:** Änderungen am Glossar werden auf die jährliche
  Veröffentlichung der öffentlich-rechtlichen Kontrollpunkte im Herbst
  abgestimmt.

# Datenmodell

Das Datenmodell beschreibt die Geschäftsobjekte des landwirtschaftlichen
Kontrollwesens und ihre Beziehungen
(<a href="#fig-conceptual-model" class="quarto-xref">Abbildung 1</a>).
Es baut auf den Begriffen des Fachglossars
(<a href="#sec-glossary" class="quarto-xref">Kapitel 2</a>) auf und legt
fest, welche Objekte für den Austausch von Kontrolldaten benötigt
werden. Es schreibt nicht vor, wie einzelne Systeme ihre Daten intern
speichern.

<div id="fig-conceptual-model">

<img src="assets/img/conceptual_model.svg" style="width:100.0%" />

Abbildung 1: Konzeptionelles Datenmodell von eCH-0264. Gestrichelt
dargestellt sind Stammdaten, auf die über Identifikatoren verwiesen
wird.

</div>

Damit rückverfolgbar ist, welche Kontrollpunkte aus welchen
Rechtsgrundlagen stammen und welche Anforderungen sie prüfen,
modellieren wir Dokument, Textstelle, Anforderung und Kontrollpunkt.
Damit Label-Organisationen beurteilen können, ob ihre spezifischen
Anforderungen geprüft wurden
(<a href="#sec-limitations" class="quarto-xref">Kapitel 1.3</a>), ist
jede Anforderung einem Programm zugeordnet.

Damit erkennbar ist, welche Kontrollpunkte tatsächlich kontrolliert
wurden (<a href="#sec-limitations" class="quarto-xref">Kapitel 1.3</a>),
hält eine Kontrolle zu jedem geprüften Kontrollpunkt einen Befund fest,
nicht nur zu den Mängeln. Ein Mangel ist ein Befund, bei dem eine
Anforderung nicht erfüllt ist.

Damit die heute fehlenden Angaben zu Massnahmen und zur Qualifikation
der Kontrollperson ausgetauscht werden können
(<a href="#sec-limitations" class="quarto-xref">Kapitel 1.3</a>),
modellieren wir Massnahme und Qualifikation.

Personen, Organisationen sowie örtliche und rechtliche Einheiten sind
Stammdaten gemäss eCH-0261 und werden wie in den heutigen Kontrolldaten
über Identifikatoren referenziert
(<a href="#sec-limitations" class="quarto-xref">Kapitel 1.3</a>).

# Haftungsausschluss

eCH-Standards, die der Verein eCH dem Anwender kostenlos zur Verfügung
stellt oder die auf eCH verweisen, haben nur den Status von
Empfehlungen. Der Verein eCH haftet in keinem Fall für Entscheidungen
oder Massnahmen, die der Anwender auf der Grundlage dieser Dokumente
trifft bzw. ergreift. Der Anwender ist dafür verantwortlich, die
Dokumente vor ihrer Verwendung selbst zu überprüfen und gegebenenfalls
fachlichen Rat einzuholen. eCH-Standards können und sollen die
technische, organisatorische oder rechtliche Beratung im Einzelfall
nicht ersetzen.

Dokumente, Verfahren, Methoden, Produkte und Standards, auf die in
eCH-Standards verwiesen wird, sind möglicherweise durch Marken-,
Urheber- oder Patentrechte geschützt. Es liegt in der ausschliesslichen
Verantwortung des Anwenders, die erforderlichen Lizenzen von den
berechtigten Personen und/oder Organisationen einzuholen.

Obwohl der Verein eCH bei der Erstellung der eCH-Standards mit
angemessener Sorgfalt vorgegangen ist, kann er keine Gewährleistung oder
Garantie dafür übernehmen, dass die bereitgestellten Informationen und
Dokumente aktuell, vollständig, richtig oder fehlerfrei sind. eCH behält
sich das Recht vor, die Inhalte der eCH-Standards jederzeit und ohne
vorherige Ankündigung zu ändern.

Jede Haftung für Schäden, die durch die Nutzung der eCH-Standards durch
den Anwender entstehen, wird im gesetzlich zulässigen Rahmen
ausgeschlossen.

# Urheberrechte

Personen, die eCH-Standards erarbeiten, bleiben Inhaber ihrer geistigen
Eigentumsrechte. Diese Personen verpflichten sich jedoch, ihre geistigen
Eigentumsrechte oder andere Rechte an geistigen Eigentumsrechten
Dritter, soweit möglich, den jeweiligen Fachgruppen und dem Verein eCH
kostenlos und zur uneingeschränkten Nutzung und Weiterentwicklung im
Rahmen des Vereinszwecks zur Verfügung zu stellen.

Die von den Fachgruppen erarbeiteten Standards dürfen unter Nennung des
jeweiligen Autors von eCH kostenlos und in uneingeschränktem Umfang
genutzt, verbreitet und weiterentwickelt werden.

eCH-Standards sind vollständig dokumentiert und frei von lizenz-
und/oder patentrechtlichen Einschränkungen. Die dazugehörige
Dokumentation kann kostenlos angefordert werden. Diese Bestimmungen
gelten jedoch nur für die von eCH erarbeiteten Standards, nicht aber für
Standards oder Produkte Dritter, die auf eCH-Standards verweisen. Die
Standards enthalten die entsprechenden Hinweise auf Rechte Dritter.

# Anhang A - Referenzen

<div id="refs" class="references csl-bib-body">

<div id="ref-blw2025aktionsplan" class="csl-entry">

<span class="csl-left-margin">\[BLW25\]
</span><span class="csl-right-inline"><span class="nocase">Bundesamt für
Landwirtschaft (BLW) u. a.</span>: [Aktionsplan Kontrollen auf
Landwirtschaftsbetrieben](https://www.blw.admin.ch/dam/de/sd-web/HtCH-BMgy5II/Aktionsplan%20Kontrollen%20Landwirtschaft%20-%20DE%20-%20von%20allen%20Teilnehmern%20unterzeichnet%2C%2004.09.25.pdf).</span>

</div>

<div id="ref-eCH-0128:1.1" class="csl-entry">

<span class="csl-left-margin">\[eCH-0128\]
</span><span class="csl-right-inline"><span class="nocase">eCH-Fachgruppe
Terminologie</span>: *[eCH-0128 Fachsprachliche Glossare in
eCH-Dokumenten](https://www.ech.ch/de/ech/ech-0128/1.1)*
(eCH-Standard) : Verein eCH, 2016</span>

</div>

<div id="ref-lbv" class="csl-entry">

<span class="csl-left-margin">\[LBV\]
</span><span class="csl-right-inline">Schweizerischer Bundesrat:
*[Verordnung vom 7. Dezember 1998 über landwirtschaftliche Begriffe und
die Anerkennung von Betriebsformen (Landwirtschaftliche
Begriffsverordnung, LBV; SR
910.91)](https://www.fedlex.admin.ch/eli/cc/1999/13/de)* :
Schweizerische Eidgenossenschaft, 1998</span>

</div>

<div id="ref-skos" class="csl-entry">

<span class="csl-left-margin">\[MiBe09\]
</span><span class="csl-right-inline">Miles, Alistair ; Bechhofer, Sean:
*[SKOS Simple Knowledge Organization System
Reference](https://www.w3.org/TR/skos-reference/)* (W3C
Recommendation) : World Wide Web Consortium (W3C), 2009</span>

</div>

<div id="ref-vkkl" class="csl-entry">

<span class="csl-left-margin">\[VKKL\]
</span><span class="csl-right-inline">Schweizerischer Bundesrat:
*[Verordnung vom 31. Oktober 2018 über die Koordination der Kontrollen
auf Landwirtschaftsbetrieben (VKKL; SR
910.15)](https://www.fedlex.admin.ch/eli/cc/2018/673/de)* :
Schweizerische Eidgenossenschaft, 2018</span>

</div>

</div>

# Anhang B - Mitwirkung und Prüfung

Folgende Personen wirken in der Arbeitsgruppe Landwirtschaftliche
Kontrolldaten der eCH-Fachgruppe AgriFood mit.

<div id="tbl-authors">

Tabelle 1: Mitglieder der Arbeitsgruppe Landwirtschaftliche
Kontrolldaten

| Name | Organisation |
|:---|:---|
| Peter Althaus | IP-Suisse |
| Matthias Baumann | Bundesamt für Landwirtschaft BLW |
| Marc Beringer | Bundesamt für Landwirtschaft BLW |
| Claudia Blumenstein | Bundesamt für Landwirtschaft BLW |
| Daniel Bretscher | Agroscope |
| Egon Brüstle | Modan AG |
| Lorenz Escher | Koordinationsgruppe Integrierte Produktion KIP |
| Jonas Eyer | Schweizer Bauernverband SBV |
| Florian Frauchiger | Vereinigung der Schweizer Kantonstierärztinnen und Kantonstierärzte VSKT |
| Marcel Friedli | Prométerre |
| Sara Gomez | Bio Suisse |
| Sabine Grob | Agriquali Schweizer Bauernverband |
| Simon Hasler | Bundesamt für Landwirtschaft BLW |
| Christoph Keller | Vereinigung der Schweizer Kantonstierärztinnen und Kantonstierärzte VSKT |
| Daniel Meyer | Bundesamt für Landwirtschaft BLW |
| Daniel Moos | bio.inspecta AG |
| Damian Oswald | Bundesamt für Landwirtschaft BLW |
| Sara Schärrer | Bundesamt für Lebensmittelsicherheit und Veterinärwesen BLV |
| Rahel Schelbert | Bundesamt für Landwirtschaft BLW |
| Monika Schober | Agrosolution AG |
| Lea Stauber | Bundesamt für Landwirtschaft BLW |
| Roman Steiger | Kontrolldienst KUT |
| Yuval Tempelman | Bundesamt für Lebensmittelsicherheit und Veterinärwesen BLV |
| Fiorella Tettamanti | Bundesamt für Lebensmittelsicherheit und Veterinärwesen BLV |
| Christian Wilda | Bundesamt für Landwirtschaft BLW |
| Meike Wollenberg Martínez | Mutterkuh Schweiz |
| Marie Zufferey | Kanton Wallis |

</div>

# Anhang C - Abkürzungen und Glossar

<div id="tbl-glossary">

Tabelle 2: **Fachglossar Kontrollwesen:** Das Fachglossar Kontrollwesen
definiert die Begriffe des landwirtschaftlichen Kontrollwesens der
Schweiz, die für den Austausch und die Wiederverwendung von
Kontrolldaten zwischen Bund, Kantonen, Kontrollstellen und
Label-Organisationen benötigt werden. Es dient als Single Source of
Truth für die semantische Interoperabilität und als Grundlage für das
künftige logische Datenmodell von eCH-0264. Definitionen mit
Quellenangabe wurden sinngemäss aus der genannten Quelle übernommen.

<table>
<colgroup>
<col style="width: 35%" />
<col style="width: 65%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Begriff</th>
<th style="text-align: left;">Beschreibung</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Acontrol</strong>
(Informationssystem für Kontrolldaten)</td>
<td style="text-align: left;"><p>Informationssystem des BLW für die
Planung, Erfassung und Verwaltung von Kontrollen nach dem
Landwirtschaftsgesetz und für die Auswertung der Kontrollergebnisse.</p>
<p><em>Verwandt</em>: Kantonales Agrarinformationssystem</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Agrarpolitisches
Informationssystem</strong> (Informationssystem für Betriebs-, Struktur-
und Beitragsdaten)</td>
<td style="text-align: left;"><p>Informationssystem des BLW für den
Vollzug des Landwirtschaftsgesetzes, das die von den Kantonen
beschafften Betriebs-, Struktur- und Direktzahlungsdaten enthält.</p>
<p><em>Verwandt</em>: Identifikator, Kantonales
Agrarinformationssystem</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>agridata.ch</strong></td>
<td style="text-align: left;"><p>Nationaler Datenübertragungsdienst für
den sicheren und standardisierten Austausch landwirtschaftlicher Daten
mit Einverständnis der Datenproduzentinnen und Datenproduzenten.</p>
<p><em>Verwandt</em>: Once-Only-Prinzip</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Akkreditierung</strong></td>
<td style="text-align: left;"><p>Formelle Bestätigung durch die
Schweizerische Akkreditierungsstelle (SAS), dass eine Kontroll- oder
Zertifizierungsstelle die Anforderungen einer bestimmten Norm erfüllt
und für einen festgelegten Geltungsbereich fachlich kompetent ist.</p>
<p><em>Verwandt</em>: Kontrollstelle</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Aktionsplan Kontrollen auf
Landwirtschaftsbetrieben</strong></td>
<td style="text-align: left;"><p>Von Bund, Kantonen und
privatrechtlichen Organisationen am 4. September 2025 unterzeichneter
Plan mit Massnahmen, um die Zahl der Grund- oder Standardkontrollen auf
höchstens eine pro Jahr und Betrieb zu senken und öffentlich-rechtliche
und privatrechtliche Kontrollen zu optimieren.</p>
<p><em>Verwandt</em>: Kontrollkoordination</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Amtliche Fachassistentin oder
amtlicher Fachassistent</strong> (AFA)</td>
<td style="text-align: left;"><p>Kontrollperson im öffentlichen
Veterinärwesen, die in der Fachrichtung Primärproduktion oder Tierschutz
ausgebildet ist und unter der Aufsicht einer amtlichen Tierärztin oder
eines amtlichen Tierarztes amtliche Kontrollen durchführt.</p>
<p><em>Oberbegriff</em>: Kontrollperson</p>
<p><em>Verwandt</em>: Qualifikation</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Anforderung</strong>
(Vorgabe)</td>
<td style="text-align: left;"><p>Einzelne verbindliche Vorgabe aus einem
Regelwerk, die auf einem Kontrollobjekt einzuhalten ist.</p>
<p><em>Verwandt</em>: Kontrollpunkt, Regelwerk</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Angemeldete
Kontrolle</strong></td>
<td style="text-align: left;"><p>Kontrolle, die der Bewirtschafterin
oder dem Bewirtschafter im Voraus angekündigt wird.</p>
<p><em>Oberbegriff</em>: Kontrollart</p>
<p><em>Verwandt</em>: Unangemeldete Kontrolle</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Begleitgruppe Landwirtschaftliche
Kontrollen</strong> (BG LaKo)</td>
<td style="text-align: left;"><p>Von BLW und Schweizer Bauernverband
gemeinsam geleitetes Gremium, das den Austausch zwischen den Akteuren
des landwirtschaftlichen Kontrollwesens etabliert und die Umsetzung des
Aktionsplans Kontrollen begleitet.</p>
<p><em>Oberbegriff</em>: Aktionsplan Kontrollen auf
Landwirtschaftsbetrieben</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Betrieb</strong>
(Ganzjahresbetrieb)</td>
<td style="text-align: left;"><p>Landwirtschaftliches Unternehmen, das
Pflanzenbau, Nutztierhaltung oder beide Betriebszweige betreibt, eine
oder mehrere Produktionsstätten umfasst, rechtlich, wirtschaftlich,
organisatorisch und finanziell selbständig sowie unabhängig von anderen
Betrieben ist, ein eigenes Betriebsergebnis ausweist und während des
ganzen Jahres bewirtschaftet wird.</p>
<p><em>Oberbegriff</em>: Kontrollobjekt</p>
<p><em>Verwandt</em>: Bewirtschafterin oder Bewirtschafter,
Produktionsstätte</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Betriebsgemeinschaft</strong></td>
<td style="text-align: left;"><p>Zusammenschluss von zwei oder mehr
Betrieben zu einem einzigen Betrieb, dessen Bewirtschafterinnen und
Bewirtschafter ihn gestützt auf einen schriftlichen Vertrag gemeinsam
auf eigene Rechnung und Gefahr führen.</p>
<p><em>Oberbegriff</em>: Betrieb</p>
<p><em>Verwandt</em>: Teilbetrieb</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Bewirtschafterin oder
Bewirtschafter</strong> (Produzent)</td>
<td style="text-align: left;"><p>Natürliche oder juristische Person oder
Personengesellschaft, die einen Betrieb auf eigene Rechnung und Gefahr
führt und damit das Geschäftsrisiko trägt.</p>
<p><em>Verwandt</em>: Betrieb, Datenproduzentin oder
Datenproduzent</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Bewirtschafterwechsel</strong>
(Betriebsleiterwechsel)</td>
<td style="text-align: left;"><p>Änderung der Person oder der Personen,
die einen Betrieb als Bewirtschafterin oder Bewirtschafter führen, zum
Beispiel durch Übergabe oder Pacht des Betriebs oder durch den Ausstieg
einer Mitbewirtschafterin oder eines Mitbewirtschafters.</p>
<p><em>Oberbegriff</em>: Bewirtschafterin oder Bewirtschafter</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Bio-Verordnung</strong> (SR
910.18)</td>
<td style="text-align: left;"><p>Verordnung des Bundes über die
biologische Landwirtschaft und die Kennzeichnung biologisch produzierter
Erzeugnisse und Lebensmittel.</p>
<p><em>Oberbegriff</em>: Regelwerk</p></td>
</tr>
<tr>
<td
style="text-align: left;"><strong>Biodiversitätsförderfläche</strong>
(BFF)</td>
<td style="text-align: left;"><p>Fläche oder Baum eines Betriebs, die
oder der nach den Anforderungen der Direktzahlungsverordnung zur
Förderung der Biodiversität bewirtschaftet wird.</p>
<p><em>Verwandt</em>: Direktzahlungsprogramm, Ökologischer
Leistungsnachweis</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Bundesamt für
Landwirtschaft</strong> (BLW)</td>
<td style="text-align: left;"><p>Bundesamt im Eidgenössischen
Departement für Wirtschaft, Bildung und Forschung (WBF), das für die
Kontrollbereiche der Direktzahlungen, der biologischen Landwirtschaft
und der pflanzlichen Lebensmittelsicherheit zuständig ist und das
Informationssystem für Kontrolldaten Acontrol betreibt.</p>
<p><em>Oberbegriff</em>: Organisation</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Bundesamt für
Lebensmittelsicherheit und Veterinärwesen</strong> (BLV)</td>
<td style="text-align: left;"><p>Bundesamt im Eidgenössischen
Departement des Innern (EDI), das auf Bundesebene für die
Kontrollrubriken Hygiene in der tierischen Primärproduktion und in der
Milchproduktion, Tierarzneimittel, Tiergesundheit, Tierverkehr,
Tierschutz und Biosicherheit verantwortlich ist.</p>
<p><em>Oberbegriff</em>: Organisation</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Bundesamt für Umwelt</strong>
(BAFU)</td>
<td style="text-align: left;"><p>Bundesamt im Eidgenössischen
Departement für Umwelt, Verkehr, Energie und Kommunikation (UVEK), das
für die Kontrollbereiche Gewässerschutz und Luftreinhaltung zuständig
ist und dafür Listen mit Kontrollpunkten und Weisungen zu
Grundkontrollen und risikobasierten Kontrollen erstellen kann.</p>
<p><em>Oberbegriff</em>: Organisation</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>BUR-Nummer</strong> (Nummer im
Betriebs- und Unternehmensregister)</td>
<td style="text-align: left;"><p>Identifikationsnummer einer örtlichen
Einheit im Betriebs- und Unternehmensregister (BUR), zum Beispiel eines
Betriebs, einer Produktionsstätte oder einer Tierhaltung.</p>
<p><em>Oberbegriff</em>: Identifikator</p>
<p><em>Verwandt</em>: TVD-Nummer,
Unternehmens-Identifikationsnummer</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Chüngeli-Problem</strong></td>
<td style="text-align: left;"><p>Verfälschung von Kontrolldaten, die
entsteht, wenn ein System Kontrollpunkten, für die kein Ergebnis
übermittelt wurde, automatisch das Ergebnis «ohne Mangel» zuweist.</p>
<p><em>Oberbegriff</em>: Kontrollergebnis</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Codeliste</strong>
(Werteliste)</td>
<td style="text-align: left;">Abschliessende Liste der zulässigen Werte
eines Merkmals, in der jeder Wert einen eindeutigen Code und eine
Definition hat.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Datenanbieterin oder
Datenanbieter</strong> (Datenanbieter)</td>
<td style="text-align: left;"><p>Organisation oder System, das Daten
über agridata.ch bereitstellt.</p>
<p><em>Oberbegriff</em>: agridata.ch</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Datenbezügerin oder
Datenbezüger</strong> (Datenbezüger)</td>
<td style="text-align: left;"><p>Organisation, die Daten bei einer
Datenanbieterin anfordert und nutzt, zum Beispiel eine
Label-Organisation, die öffentlich-rechtliche Kontrolldaten bezieht.</p>
<p><em>Oberbegriff</em>: agridata.ch</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Datenprodukt</strong></td>
<td style="text-align: left;"><p>Standardisiertes Paket von Daten, das
eine Datenanbieterin über agridata.ch zum Bezug bereitstellt.</p>
<p><em>Oberbegriff</em>: agridata.ch</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Datenproduzentin oder
Datenproduzent</strong> (Datenproduzent)</td>
<td style="text-align: left;"><p>Bewirtschafterin oder Bewirtschafter,
Tierhalterin oder Tierhalter, deren oder dessen Daten nur mit ihrem oder
seinem Einverständnis an Dritte weitergegeben werden dürfen.</p>
<p><em>Oberbegriff</em>: agridata.ch</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Direktzahlungsprogramm</strong>
(Direktzahlungsart)</td>
<td style="text-align: left;"><p>Öffentlich-rechtliches Programm nach
der Direktzahlungsverordnung, für dessen Erfüllung die Bewirtschafterin
oder der Bewirtschafter Direktzahlungen erhält, zum Beispiel ein
Tierwohlbeitrag oder der Biodiversitätsbeitrag.</p>
<p><em>Oberbegriff</em>: Programm</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Direktzahlungsverordnung</strong>
(SR 910.13)</td>
<td style="text-align: left;"><p>Verordnung des Bundes, welche die
Voraussetzungen, das Verfahren und die Höhe der Direktzahlungen an die
Landwirtschaft, einschliesslich des ökologischen Leistungsnachweises,
sowie die Kontrollen und die Kürzungen der Direktzahlungen regelt.</p>
<p><em>Oberbegriff</em>: Regelwerk</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Einverständnis</strong>
(Datenfreigabe)</td>
<td style="text-align: left;"><p>Zustimmung einer Datenproduzentin oder
eines Datenproduzenten zur Weitergabe bestimmter Daten an eine
Datenbezügerin.</p>
<p><em>Oberbegriff</em>: agridata.ch</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Entsprechung von
Kontrollpunkten</strong> (Kontrollpunkt-Mapping)</td>
<td style="text-align: left;"><p>Beziehung zwischen zwei Kontrollpunkten
verschiedener Herausgeberinnen, die angibt, ob sie dieselben,
weitergehende oder engere Anforderungen prüfen.</p>
<p><em>Oberbegriff</em>: Kontrollpunkt</p>
<p><em>Verwandt</em>: Anforderung</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Ergebnis Rubrik</strong>
(Rubrikergebnis)</td>
<td style="text-align: left;"><p>Kontrollergebnis zu einer
Kontrollrubrik als Ganzes, das entweder direkt erfasst oder aus den
Ergebnissen ihrer Kontrollpunkte abgeleitet wird.</p>
<p><em>Oberbegriff</em>: Kontrollergebnis</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Fokuskontrollpunkt</strong>
(FKP)</td>
<td style="text-align: left;"><p>Kontrollpunkt des ÖLN oder eines
Direktzahlungsprogramms, der bei einer Grundkontrolle zwingend geprüft
werden muss, wenn er im Kontrollauftrag enthalten ist.</p>
<p><em>Oberbegriff</em>: Kontrollpunkt</p></td>
</tr>
<tr>
<td
style="text-align: left;"><strong>Gemeinschaftsweidebetrieb</strong></td>
<td style="text-align: left;"><p>Landwirtschaftliches Unternehmen, das
der gemeinschaftlichen Weidehaltung von Tieren dient,
Gemeinschaftsweiden sowie Gebäude oder Einrichtungen für die
Weidehaltung aufweist und von einer öffentlich-rechtlichen Körperschaft,
einer Allmendkorporation oder einer Personengesellschaft bewirtschaftet
wird.</p>
<p><em>Oberbegriff</em>: Kontrollobjekt</p>
<p><em>Verwandt</em>: Sömmerungsbetrieb</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Grundkontrolle</strong></td>
<td style="text-align: left;"><p>Kontrolle, mit der überprüft wird, ob
die Anforderungen auf dem ganzen Betrieb eingehalten werden, und die in
einer vorgeschriebenen Mindesthäufigkeit durchgeführt wird.</p>
<p><em>Oberbegriff</em>: Kontrolle</p>
<p><em>Verwandt</em>: Kontrollgrund</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Gültigkeitszeitraum</strong></td>
<td style="text-align: left;">Zeitspanne zwischen einem Anfangs- und
einem Enddatum, während der eine bestimmte Fassung eines Regelwerks,
einer Kontrollrubrik, eines Kontrollpunkts oder eines Zertifikats
anzuwenden ist.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Herausgeberin von
Kontrollpunkten</strong></td>
<td style="text-align: left;"><p>Organisation, die Kontrollpunkte
festlegt, veröffentlicht und für deren Inhalt verantwortlich ist.</p>
<p><em>Oberbegriff</em>: Organisation</p>
<p><em>Verwandt</em>: Kontrollpunkt</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Identifikator</strong>
(Identifikationsnummer)</td>
<td style="text-align: left;">Zeichenfolge, die ein Objekt innerhalb
eines bestimmten Registers oder Systems eindeutig bezeichnet.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Interoperabilität</strong></td>
<td style="text-align: left;">Fähigkeit von Organisationen und Systemen,
Daten auszutauschen und diese Daten ohne zusätzliche Absprachen
weiterzuverwenden.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kantonale
Betriebsidentifikationsnummer</strong> (Kantonale Betriebsnummer)</td>
<td style="text-align: left;"><p>Identifikationsnummer eines Betriebs im
kantonalen Agrarinformationssystem.</p>
<p><em>Oberbegriff</em>: Identifikator</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kantonale
Personenidentifikationsnummer</strong> (Kantonale Personennummer)</td>
<td style="text-align: left;"><p>Identifikationsnummer einer
Bewirtschafterin oder eines Bewirtschafters oder einer Tierhalterin oder
eines Tierhalters im kantonalen Agrarinformationssystem.</p>
<p><em>Oberbegriff</em>: Identifikator</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kantonale Vollzugsbehörde</strong>
(Kantonale Vollzugsstelle)</td>
<td style="text-align: left;"><p>Kantonale Verwaltungseinheit, die für
den Vollzug bestimmter Verordnungen zuständig ist und dafür Kontrollen
durchführt oder in Auftrag gibt und deren Ergebnisse verwertet, zum
Beispiel ein Landwirtschaftsamt, ein Veterinärdienst oder ein kantonales
Laboratorium.</p>
<p><em>Oberbegriff</em>: Organisation</p>
<p><em>Verwandt</em>: Kontrollkoordinationsstelle</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kantonales
Agrarinformationssystem</strong> (KAIS)</td>
<td style="text-align: left;"><p>Informationssystem eines Kantons, in
dem Betriebs- und Strukturdaten erfasst und Kontrolldaten an Acontrol
übermittelt werden.</p>
<p><em>Verwandt</em>: Acontrol, Agrarpolitisches
Informationssystem</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kantonsspezifischer
Kontrollpunkt</strong></td>
<td style="text-align: left;"><p>Kontrollpunkt, den eine kantonale
Vollzugsbehörde zusätzlich zu den Kontrollpunkten des Bundes
festlegt.</p>
<p><em>Oberbegriff</em>: Kontrollpunkt</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollart</strong></td>
<td style="text-align: left;"><p>Merkmal einer Kontrolle, das angibt, ob
sie der Bewirtschafterin oder dem Bewirtschafter im Voraus angekündigt
wurde, nämlich angemeldete oder nicht angemeldete Kontrolle.</p>
<p><em>Verwandt</em>: Kontrollgrund, Kontrollmethode</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollbereich</strong></td>
<td style="text-align: left;">Oberste Gliederungsebene der
öffentlich-rechtlichen Kontrollpunkte, die ein Rechtsgebiet oder eine
Gruppe von Programmen umfasst, zum Beispiel Lebensmittelsicherheit oder
Tierwohl.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollbericht</strong>
(Kontrollprotokoll)</td>
<td style="text-align: left;"><p>Dokument, das die Kontrollergebnisse,
die festgestellten Mängel und die angeordneten Massnahmen einer
Kontrolle für die Bewirtschafterin oder den Bewirtschafter
zusammenfasst.</p>
<p><em>Oberbegriff</em>: Nachweis</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrolldaten</strong></td>
<td style="text-align: left;"><p>Daten, die bei der Planung,
Durchführung und Auswertung von Kontrollen entstehen, nämlich
Kontrollgrunddaten, Kontrollergebnisse sowie Informationen zu Massnahmen
und Strafverfahren.</p>
<p><em>Verwandt</em>: Acontrol</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrolldatum</strong></td>
<td style="text-align: left;"><p>Datum, an dem eine Kontrolle
durchgeführt wurde.</p>
<p><em>Oberbegriff</em>: Kontrolle</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrolle</strong>
(Betriebskontrolle)</td>
<td style="text-align: left;"><p>Überprüfung der Einhaltung von
Anforderungen auf einem oder mehreren Kontrollobjekten durch eine
Kontrollstelle an einem bestimmten Datum.</p>
<p><em>Verwandt</em>: Kontrollobjekt, Kontrollstelle</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrolleinheit</strong></td>
<td style="text-align: left;"><p>Gesamtheit der Kontrollobjekte, die bei
einer Kontrolle gemeinsam kontrolliert werden.</p>
<p><em>Oberbegriff</em>: Kontrollobjekt</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollergebnis</strong>
(Befund)</td>
<td style="text-align: left;"><p>Feststellung zu einem Kontrollpunkt,
einer Punktegruppe oder einer Kontrollrubrik bei einer Kontrolle, zum
Beispiel «ohne Mangel», «Mangel», «nicht zutreffend» oder «nicht
kontrolliert».</p>
<p><em>Verwandt</em>: Kontrollpunkt</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollgrund</strong></td>
<td style="text-align: left;"><p>Anlass, aus dem die Kontrollpunkte
einer Kontrollrubrik bei einer Kontrolle geprüft werden, zum Beispiel
eine Grundkontrolle, eine Nachkontrolle oder ein Verdacht.</p>
<p><em>Verwandt</em>: Kontrollart, Kontrollmethode,
Kontrollumfang</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollgrunddaten</strong></td>
<td style="text-align: left;"><p>Kontrolldaten, die eine Kontrolle
definieren und beschreiben, nämlich die Identifikation des
Kontrollobjekts, der Kontrollinhalt, das Kontrolldatum, die
Kontrollstelle, der Kontrollgrund, die Kontrollart und der
Kontrollstatus.</p>
<p><em>Oberbegriff</em>: Kontrolldaten</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollinhalt</strong></td>
<td style="text-align: left;"><p>Gesamtheit der Kontrollrubriken, die
bei einer Kontrolle geprüft werden.</p>
<p><em>Oberbegriff</em>: Kontrolle</p>
<p><em>Verwandt</em>: Kontrollrubrik, Kontrollumfang</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollkoordination</strong></td>
<td style="text-align: left;"><p>Abstimmung der Grundkontrollen
verschiedener Vollzugsbehörden und Kontrollstellen, sodass ein Betrieb
in der Regel nicht mehr als eine Grundkontrolle pro Kalenderjahr
hat.</p>
<p><em>Oberbegriff</em>: Kontrolle</p>
<p><em>Verwandt</em>: Begleitgruppe Landwirtschaftliche Kontrollen,
Kontrollkoordinationsstelle</p></td>
</tr>
<tr>
<td
style="text-align: left;"><strong>Kontrollkoordinationsstelle</strong>
(KKS)</td>
<td style="text-align: left;"><p>Vom Kanton bezeichnete Stelle, welche
die Grundkontrollen auf den Betrieben koordiniert und den
Kontrollstellen vor Beginn einer Kontrollperiode mitteilt, auf welchen
Betrieben sie welche Bereiche wann und ob angemeldet oder unangemeldet
zu kontrollieren haben.</p>
<p><em>Oberbegriff</em>: Organisation</p>
<p><em>Verwandt</em>: Kantonale Vollzugsbehörde,
Kontrollkoordination</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollmethode</strong>
(Erhebungsmethode)</td>
<td style="text-align: left;"><p>Verfahren, mit dem bei einer Kontrolle
geprüft wird, ob Anforderungen eingehalten sind, zum Beispiel eine
Vor-Ort-Kontrolle, eine Verwaltungskontrolle, eine Probenahme mit
Laboranalyse, ein Gespräch mit der Bewirtschafterin oder dem
Bewirtschafter oder die Prüfung von Aufzeichnungen und Dokumenten.</p>
<p><em>Verwandt</em>: Kontrollart, Nachweis</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollobjekt</strong>
(Kontrollierte Betriebseinheit)</td>
<td style="text-align: left;"><p>Betriebseinheit, Tierhaltung oder
Person, auf die sich eine Kontrolle bezieht, zum Beispiel ein Betrieb,
eine Produktionsstätte, ein Sömmerungs- oder Gemeinschaftsweidebetrieb,
eine Betriebsgemeinschaft oder eine Tierhaltung.</p>
<p><em>Verwandt</em>: Kontrolle</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollperiode</strong></td>
<td style="text-align: left;"><p>Zeitraum, für den die
Kontrollkoordinationsstelle den Kontrollstellen die durchzuführenden
Kontrollen zuteilt.</p>
<p><em>Oberbegriff</em>: Kontrolle</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollperson</strong>
(Inspektor)</td>
<td style="text-align: left;"><p>Natürliche Person, die als Angestellte
oder im Auftrag einer Kontrollstelle oder einer kantonalen
Vollzugsbehörde Kontrollen durchführt und dafür über die erforderliche
Qualifikation verfügt.</p>
<p><em>Verwandt</em>: Kontrollstelle, Qualifikation</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollpunkt</strong>
(Checkpunkt)</td>
<td style="text-align: left;"><p>Prüfgegenstand einer Kontrolle, der
eine oder mehrere Anforderungen umfasst und für den bei einer Kontrolle
genau ein Kontrollergebnis festgehalten wird.</p>
<p><em>Oberbegriff</em>: Kontrollrubrik</p>
<p><em>Verwandt</em>: Anforderung, Herausgeberin von Kontrollpunkten,
Kontrollergebnis</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollrubrik</strong>
(Rubrik)</td>
<td style="text-align: left;"><p>Thematische Sammlung von
Kontrollpunkten innerhalb eines Kontrollbereichs, zum Beispiel
«Tierarzneimittel» im Kontrollbereich Lebensmittelsicherheit.</p>
<p><em>Oberbegriff</em>: Kontrollbereich</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollstelle</strong>
(Inspektionsstelle)</td>
<td style="text-align: left;"><p>Öffentlich-rechtliche oder
privatrechtliche Organisation, die Kontrollen auf Betrieben durchführt,
im öffentlich-rechtlichen Bereich im Auftrag der zuständigen kantonalen
Vollzugsbehörde, im privatrechtlichen Bereich im Auftrag einer
Label-Organisation oder der Bewirtschafterin oder des
Bewirtschafters.</p>
<p><em>Oberbegriff</em>: Organisation</p>
<p><em>Verwandt</em>: Akkreditierung, Kontrollperson,
Zertifizierungsstelle</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kontrollumfang</strong></td>
<td style="text-align: left;"><p>Teil einer Kontrolle, der angibt,
welche Kontrollrubriken, Punktegruppen oder Kontrollpunkte aus einem
bestimmten Kontrollgrund geprüft wurden, mit den zugehörigen
Kontrollergebnissen.</p>
<p><em>Oberbegriff</em>: Kontrolle</p>
<p><em>Verwandt</em>: Chüngeli-Problem, Kontrollgrund,
Kontrollinhalt</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kürzung von
Direktzahlungen</strong> (DZ-Kürzung)</td>
<td style="text-align: left;"><p>Verwaltungssanktion, mit der der Kanton
die Direktzahlungen einer Bewirtschafterin oder eines Bewirtschafters
wegen Mängeln nach Anhang 8 der Direktzahlungsverordnung reduziert.</p>
<p><em>Oberbegriff</em>: Massnahme</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Label-Organisation</strong>
(Labelorganisation)</td>
<td style="text-align: left;"><p>Privatrechtliche Organisation, die in
Richtlinien Anforderungen an Produkte oder Produktionspraktiken
festlegt, deren Einhaltung zur Verwendung eines Labels berechtigt, und
diese durch Kontrollen und Zertifizierung prüfen lässt.</p>
<p><em>Oberbegriff</em>: Organisation</p>
<p><em>Verwandt</em>: Programm, Richtlinie</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Label-Programm</strong></td>
<td style="text-align: left;"><p>Privatrechtliches Programm einer
Label-Organisation, dessen Erfüllung zur Verwendung eines Labels
berechtigt.</p>
<p><em>Oberbegriff</em>: Programm</p>
<p><em>Verwandt</em>: Label-Organisation</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Landwirtschaftliche
Begriffsverordnung</strong> (SR 910.91)</td>
<td style="text-align: left;"><p>Verordnung des Bundes, die
landwirtschaftliche Begriffe wie Bewirtschafter, Betrieb,
Produktionsstätte und Tierhaltung für das Landwirtschaftsrecht definiert
und die Anerkennung von Betrieben regelt.</p>
<p><em>Oberbegriff</em>: Regelwerk</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Mangel</strong>
(Nichtkonformität)</td>
<td style="text-align: left;"><p>Kontrollergebnis, das festhält, dass
eine oder mehrere Anforderungen eines Kontrollpunkts nicht eingehalten
sind.</p>
<p><em>Oberbegriff</em>: Kontrollergebnis</p>
<p><em>Verwandt</em>: Massnahme, Möglicher Mangel</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Massnahme</strong>
(Verwaltungsmassnahme)</td>
<td style="text-align: left;"><p>Folge, die eine zuständige Organisation
aufgrund eines oder mehrerer Mängel anordnet, zum Beispiel eine Kürzung
von Direktzahlungen, eine Verwarnung, eine Auflage zur Mängelbehebung,
eine Nachkontrolle oder eine Label-Sanktion.</p>
<p><em>Verwandt</em>: Mangel</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Meine Agrardatenfreigabe</strong>
(MAF)</td>
<td style="text-align: left;"><p>Anwendung, mit der zum Beispiel
Label-Organisationen mit dem Einverständnis ihrer Mitglieder deren
Kontrolldaten beziehen können.</p>
<p><em>Oberbegriff</em>: agridata.ch</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Meldepflicht bei
Mängeln</strong></td>
<td style="text-align: left;"><p>Pflicht einer Kontrollperson, einen
offensichtlichen Verstoss, den sie bei einer Kontrolle feststellt, der
zuständigen Vollzugsbehörde zu melden, auch wenn die Einhaltung der
betreffenden Bestimmung nicht zu ihrem Kontrollauftrag gehört.</p>
<p><em>Verwandt</em>: Kontrollperson, Mangel</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Merkmalskatalog
Acontrol</strong></td>
<td style="text-align: left;"><p>Vorgabe des BLW zur Schnittstelle von
Acontrol, die zusammen mit dem XML-Schema (XSD) festlegt, wie
Kontrolldaten aus kantonalen Informationssystemen in Acontrol
hochzuladen sind.</p>
<p><em>Oberbegriff</em>: Acontrol</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Möglicher Mangel</strong>
(Mangeltyp)</td>
<td style="text-align: left;"><p>Im Voraus festgelegte, typische
Abweichung zu einem Kontrollpunkt, auf die bei der Erfassung eines
Mangels verwiesen werden kann.</p>
<p><em>Oberbegriff</em>: Kontrollpunkt</p>
<p><em>Verwandt</em>: Mangel, Massnahme</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Nachkontrolle</strong></td>
<td style="text-align: left;"><p>Risikobasierte Kontrolle, mit der
festgestellt wird, ob die bei einer früheren Kontrolle festgestellten
Mängel behoben worden sind.</p>
<p><em>Oberbegriff</em>: Risikobasierte Kontrolle</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Nachweis</strong>
(Mediendaten)</td>
<td style="text-align: left;">Datei, die eine Kontrolle, ein
Kontrollergebnis oder einen Mangel belegt, zum Beispiel ein Foto, ein
Dokument oder ein Satellitenbild.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Nicht kontrolliert</strong>
(NK)</td>
<td style="text-align: left;"><p>Wert eines Kontrollergebnisses, der
angibt, dass ein Kontrollpunkt, eine Punktegruppe oder eine
Kontrollrubrik, die für das Kontrollobjekt relevant ist, bei der
Kontrolle nicht geprüft wurde.</p>
<p><em>Oberbegriff</em>: Kontrollergebnis</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Nicht zutreffend</strong> (Nicht
anwendbar)</td>
<td style="text-align: left;"><p>Wert eines Kontrollergebnisses, der
angibt, dass ein Kontrollpunkt, eine Punktegruppe oder eine
Kontrollrubrik auf das Kontrollobjekt nicht anwendbar ist, zum Beispiel
weil die betreffende Tierkategorie nicht gehalten wird.</p>
<p><em>Oberbegriff</em>: Kontrollergebnis</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Once-Only-Prinzip</strong></td>
<td style="text-align: left;">Grundsatz, nach dem Daten nur einmal
erfasst werden müssen und danach mehrfach genutzt werden können.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Organisation</strong></td>
<td style="text-align: left;">Behörde, Unternehmen oder Verein, das im
landwirtschaftlichen Kontrollwesen eine oder mehrere Rollen einnimmt,
zum Beispiel als Herausgeberin von Kontrollpunkten, Auftraggeberin,
Kontrollstelle, Zertifizierungsstelle, Datenanbieterin oder
Datenbezügerin.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Privatrechtliche
Kontrolle</strong> (Labelkontrolle)</td>
<td style="text-align: left;"><p>Kontrolle, die im Auftrag einer
privatrechtlichen Organisation gestützt auf einen Vertrag und deren
Richtlinien durchgeführt wird.</p>
<p><em>Oberbegriff</em>: Kontrolle</p>
<p><em>Verwandt</em>: Label-Organisation, Rechtsnatur</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Probenahme und
Laboranalyse</strong></td>
<td style="text-align: left;"><p>Kontrollmethode, bei der auf dem
Kontrollobjekt Proben genommen und in einem Labor analysiert werden, zum
Beispiel bei Kontrollen zu Pflanzenschutzmitteln.</p>
<p><em>Oberbegriff</em>: Kontrollmethode</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Produktionsstätte</strong></td>
<td style="text-align: left;"><p>Einheit von Land, Gebäuden und
Einrichtungen, die räumlich als solche erkennbar und von anderen
Produktionsstätten getrennt ist und auf der eine oder mehrere Personen
tätig sind.</p>
<p><em>Oberbegriff</em>: Kontrollobjekt</p>
<p><em>Verwandt</em>: BUR-Nummer, Betrieb, Tierhaltung</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Programm</strong></td>
<td style="text-align: left;"><p>Gesamtheit von Anforderungen, für deren
Einhaltung ein Betrieb Beiträge erhält oder ein Label verwenden darf und
an der er sich durch Anmeldung beteiligt.</p>
<p><em>Verwandt</em>: Label-Organisation</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Programmerfüllung</strong></td>
<td style="text-align: left;"><p>Gesamtbeurteilung, ob ein Betrieb die
Anforderungen eines Programms während eines Zeitraums erfüllt.</p>
<p><em>Oberbegriff</em>: Programm</p>
<p><em>Verwandt</em>: Programmteilnahme, Zertifikat</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Programmteilnahme</strong>
(Programmanmeldung)</td>
<td style="text-align: left;"><p>Beteiligung eines Betriebs an einem
Programm während eines bestimmten Zeitraums aufgrund einer
Anmeldung.</p>
<p><em>Oberbegriff</em>: Programm</p>
<p><em>Verwandt</em>: Programmerfüllung</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Punktegruppe</strong></td>
<td style="text-align: left;"><p>Gliederungsebene zwischen
Kontrollrubrik und Kontrollpunkt, die zusammengehörende Kontrollpunkte
einer Kontrollrubrik bündelt.</p>
<p><em>Oberbegriff</em>: Kontrollrubrik</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Qualifikation</strong></td>
<td style="text-align: left;"><p>Nachgewiesene Befähigung einer
Kontrollperson, Kontrollen in einem bestimmten Bereich
durchzuführen.</p>
<p><em>Verwandt</em>: Kontrollperson</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Rechtliche
Interoperabilität</strong></td>
<td style="text-align: left;"><p>Interoperabilität, bei der
Organisationen aufgrund der Rechtsgrundlagen und Einwilligungen Daten
untereinander austauschen dürfen.</p>
<p><em>Oberbegriff</em>: Interoperabilität</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Rechtsnatur</strong></td>
<td style="text-align: left;"><p>Eigenschaft eines Regelwerks, einer
Kontrolle, eines Programms oder einer Massnahme, die angibt, ob sie auf
öffentlichem Recht oder auf privatrechtlichen Verträgen beruht.</p>
<p><em>Verwandt</em>: Privatrechtliche Kontrolle, Öffentlich-rechtliche
Kontrolle</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Regelwerk</strong></td>
<td style="text-align: left;"><p>Schriftlich festgelegte Sammlung von
Anforderungen, die von einer Organisation in einer bestimmten Fassung
erlassen wird, zum Beispiel ein Gesetz, eine Verordnung, eine Weisung,
eine Richtlinie oder ein Reglement.</p>
<p><em>Verwandt</em>: Anforderung, Rechtsnatur</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Richtlinie</strong>
(Reglement)</td>
<td style="text-align: left;"><p>Regelwerk einer privatrechtlichen
Organisation, das Anforderungen an die Produktion festlegt, zum Beispiel
für die Verwendung eines Labels oder als vom BLW genehmigte Regelung für
den ÖLN.</p>
<p><em>Oberbegriff</em>: Regelwerk</p>
<p><em>Verwandt</em>: Label-Organisation</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Risikobasierte Kontrolle</strong>
(Zusätzliche Kontrolle)</td>
<td style="text-align: left;"><p>Kontrolle, die zusätzlich zu den
Grundkontrollen aufgrund von Mängeln bei früheren Kontrollen, eines
begründeten Verdachts, wesentlicher Änderungen auf dem Betrieb oder
jährlich festgelegter Risikobereiche durchgeführt wird.</p>
<p><em>Oberbegriff</em>: Kontrolle</p>
<p><em>Verwandt</em>: Kontrollgrund</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Sanktionspunkte</strong>
(Punkte)</td>
<td style="text-align: left;"><p>Masszahl, mit der ein Regelwerk einen
Mangel bewertet und aus deren Summe die Höhe einer Kürzung oder der
Wegfall von Beiträgen berechnet wird.</p>
<p><em>Verwandt</em>: Kürzung von Direktzahlungen, Massnahme,
Wiederholungsfall</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Schweregrad</strong></td>
<td style="text-align: left;"><p>Merkmal eines Mangels, das angibt, ob
er geringfügig, wesentlich oder schwerwiegend ist.</p>
<p><em>Oberbegriff</em>: Mangel</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Selbstdeklaration</strong>
(Selbstcheckliste)</td>
<td style="text-align: left;"><p>Schriftliche Bestätigung der
Bewirtschafterin oder des Bewirtschafters, bestimmte Anforderungen
einzuhalten, auf die sich eine Kontrolle stützen kann, zum Beispiel zu
den sozialen Anforderungen oder zu baulichen Änderungen seit der letzten
Kontrolle.</p>
<p><em>Verwandt</em>: Kontrollmethode, Nachweis</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Semantische
Interoperabilität</strong></td>
<td style="text-align: left;"><p>Interoperabilität, bei der
Datenanbieter und Datenbezüger ausgetauschten Daten dieselbe Bedeutung
beimessen, weil sie Begriffe aus demselben Glossar verwenden.</p>
<p><em>Oberbegriff</em>: Interoperabilität</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Stammdaten</strong>
(Referenzdaten)</td>
<td style="text-align: left;"><p>Daten, die über viele Kontrollen hinweg
unverändert gelten und auf die Transaktionsdaten verweisen, zum Beispiel
Kontrollpunkte, Kontrollrubriken, Kontrollstellen und Codelisten.</p>
<p><em>Verwandt</em>: Codeliste, Transaktionsdaten</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Status der Kontrolle</strong>
(Kontrollstatus)</td>
<td style="text-align: left;"><p>Bearbeitungsstand einer Kontrolle von
der Planung über die Erfassung und Freigabe der Ergebnisse und die
Massnahmen bis zur Freigabe der Entscheide.</p>
<p><em>Oberbegriff</em>: Kontrolle</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Sömmerungsbetrieb</strong></td>
<td style="text-align: left;"><p>Landwirtschaftliches Unternehmen, das
der Sömmerung von Tieren dient, von den Betrieben der Bestösser örtlich
getrennt ist, Sömmerungsweiden sowie die dafür nötigen Gebäude oder
Einrichtungen aufweist, während der Sömmerung bewirtschaftet wird und
von anderen Sömmerungsbetrieben unabhängig ist.</p>
<p><em>Oberbegriff</em>: Kontrollobjekt</p>
<p><em>Verwandt</em>: Betrieb, Kontrolleinheit</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Technische
Interoperabilität</strong></td>
<td style="text-align: left;"><p>Interoperabilität, bei der Systeme
Daten über gemeinsame Datenstrukturen, Formate und Schnittstellen
maschinell austauschen.</p>
<p><em>Oberbegriff</em>: Interoperabilität</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Teilbetrieb</strong></td>
<td style="text-align: left;"><p>Organisatorisch abgegrenzter Teil eines
Betriebs, der für eine Kontrolle, eine Programmteilnahme oder eine
Zertifizierung gesondert betrachtet wird.</p>
<p><em>Oberbegriff</em>: Kontrollobjekt</p>
<p><em>Verwandt</em>: Betriebsgemeinschaft, Produktionsstätte,
Tierhaltung</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Tierhalterin oder
Tierhalter</strong> (Tierhalter/in)</td>
<td style="text-align: left;"><p>Natürliche oder juristische Person,
Personengesellschaft oder öffentlich-rechtliche Körperschaft, die eine
Tierhaltung auf eigene Rechnung und Gefahr führt.</p>
<p><em>Verwandt</em>: Bewirtschafterin oder Bewirtschafter,
Tierhaltung</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Tierhaltung</strong></td>
<td style="text-align: left;"><p>Stallungen und Einrichtungen, ohne
Weideunterstände oder Weidstadel, zum regelmässigen Halten von Tieren
auf einer Produktionsstätte oder auf einem Sömmerungs- oder
Gemeinschaftsweidebetrieb.</p>
<p><em>Oberbegriff</em>: Kontrollobjekt</p>
<p><em>Verwandt</em>: Produktionsstätte, TVD-Nummer</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Transaktionsdaten</strong>
(Bewegungsdaten)</td>
<td style="text-align: left;"><p>Kontrolldaten, die bei einer einzelnen
Kontrolle entstehen, zum Beispiel Kontrollgrunddaten, Kontrollergebnisse
und Massnahmen.</p>
<p><em>Oberbegriff</em>: Kontrolldaten</p>
<p><em>Verwandt</em>: Stammdaten</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>TVD-Nummer</strong> (TVD ID)</td>
<td style="text-align: left;"><p>Von der Identitas AG zugeteilte
Identifikationsnummer einer Tierhaltung oder eines registrierten
Fleischverarbeitungs- oder Fleischhandelsbetriebs in der
Tierverkehrsdatenbank.</p>
<p><em>Oberbegriff</em>: Identifikator</p>
<p><em>Verwandt</em>: BUR-Nummer, Tierhaltung</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Unangemeldete Kontrolle</strong>
(Nicht angemeldete Kontrolle)</td>
<td style="text-align: left;"><p>Kontrolle, die der Bewirtschafterin
oder dem Bewirtschafter in keiner Weise angekündigt wird, auch nicht
kurzfristig per Telefon.</p>
<p><em>Oberbegriff</em>: Kontrollart</p></td>
</tr>
<tr>
<td
style="text-align: left;"><strong>Unternehmens-Identifikationsnummer</strong>
(UID)</td>
<td style="text-align: left;"><p>Vom Bundesamt für Statistik
zugewiesene, unveränderliche Nummer im Format CHE-123.456.789, die eine
rechtliche Einheit (UID-Einheit) im UID-Register eindeutig
identifiziert.</p>
<p><em>Oberbegriff</em>: Identifikator</p>
<p><em>Verwandt</em>: BUR-Nummer</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Verdachtskontrolle</strong></td>
<td style="text-align: left;"><p>Risikobasierte Kontrolle, die bei
begründetem Verdacht auf Nichteinhaltung von Vorschriften durchgeführt
wird.</p>
<p><em>Oberbegriff</em>: Risikobasierte Kontrolle</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Verordnung über den mehrjährigen
nationalen Kontrollplan für die Lebensmittelkette und die
Gebrauchsgegenstände</strong> (SR 817.032)</td>
<td style="text-align: left;"><p>Verordnung des Bundes, welche die
Umsetzung des mehrjährigen nationalen Kontrollplans sowie die Grundsätze
und Zeitspannen der amtlichen Kontrollen entlang der Lebensmittelkette
und bei Gebrauchsgegenständen regelt.</p>
<p><em>Oberbegriff</em>: Regelwerk</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Verordnung über die Koordination
der Kontrollen auf Landwirtschaftsbetrieben</strong> (SR 910.15)</td>
<td style="text-align: left;"><p>Verordnung des Bundes, welche die
allgemeinen Anforderungen an Grundkontrollen und risikobasierte
Kontrollen, an Kontrollstellen und an die Koordination der Kontrollen
auf Landwirtschaftsbetrieben regelt.</p>
<p><em>Oberbegriff</em>: Regelwerk</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Verordnung über
Informationssysteme im Bereich der Landwirtschaft</strong> (SR
919.117.71)</td>
<td style="text-align: left;"><p>Verordnung des Bundes, welche die
Informationssysteme der Landwirtschaft, darunter Acontrol, sowie die
Weitergabe der darin enthaltenen Daten regelt.</p>
<p><em>Oberbegriff</em>: Regelwerk</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Verwaltungskontrolle</strong>
(Administrative Kontrolle)</td>
<td style="text-align: left;"><p>Kontrollmethode, bei der die
administrativen Daten des Betriebs überprüft werden, ohne dass der
Betrieb vor Ort besucht wird.</p>
<p><em>Oberbegriff</em>: Kontrollmethode</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Vor-Ort-Kontrolle</strong>
(Kontrolle auf dem Betrieb)</td>
<td style="text-align: left;"><p>Kontrollmethode, bei der die
Kontrollperson das Kontrollobjekt aufsucht.</p>
<p><em>Oberbegriff</em>: Kontrollmethode</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Wiederholungsfall</strong>
(Wiederholung)</td>
<td style="text-align: left;"><p>Mangel, der beim selben Kontrollpunkt
bereits in einer Kontrolle für das gleiche Beitragsjahr oder für eines
der drei vorangehenden Beitragsjahre bei derselben Bewirtschafterin oder
demselben Bewirtschafter festgestellt wurde.</p>
<p><em>Oberbegriff</em>: Mangel</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Zertifikat</strong>
(Zertifizierungsbestätigung)</td>
<td style="text-align: left;"><p>Bestätigung einer
Zertifizierungsstelle, dass ein Kontrollobjekt die Anforderungen eines
Programms während eines Gültigkeitszeitraums erfüllt.</p>
<p><em>Oberbegriff</em>: Zertifizierung</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Zertifizierung</strong></td>
<td style="text-align: left;"><p>Verfahren, in dem eine
Zertifizierungsstelle auf Grundlage von Kontrollergebnissen bestätigt,
dass ein Kontrollobjekt die Anforderungen eines Programms erfüllt.</p>
<p><em>Verwandt</em>: Zertifizierungsstelle</p></td>
</tr>
<tr>
<td
style="text-align: left;"><strong>Zertifizierungsstelle</strong></td>
<td style="text-align: left;"><p>Organisation, die auf Grundlage von
Kontrollergebnissen entscheidet, ob ein Zertifikat erteilt,
aufrechterhalten, suspendiert oder entzogen wird.</p>
<p><em>Oberbegriff</em>: Organisation</p>
<p><em>Verwandt</em>: Zertifikat</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Zwischenkontrolle</strong></td>
<td style="text-align: left;"><p>Risikobasierte Kontrolle zwischen zwei
Grundkontrollen, die durchgeführt wird, wenn der Kanton beim Betrieb ein
erhöhtes individuelles Risiko festgelegt hat oder wenn bei einer
Grundkontrolle wichtige Elemente nicht überprüft werden konnten.</p>
<p><em>Oberbegriff</em>: Risikobasierte Kontrolle</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Öffentlich-rechtliche
Kontrolle</strong> (Amtliche Kontrolle)</td>
<td style="text-align: left;"><p>Kontrolle, die im Auftrag einer Behörde
gestützt auf Bundesrecht oder kantonales Recht durchgeführt wird.</p>
<p><em>Oberbegriff</em>: Kontrolle</p>
<p><em>Verwandt</em>: Privatrechtliche Kontrolle, Rechtsnatur</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Ökologischer
Leistungsnachweis</strong> (ÖLN)</td>
<td style="text-align: left;"><p>Gesamtheit der Anforderungen an die
artgerechte Haltung der Nutztiere und an eine umweltschonende
Bewirtschaftung, die auf dem gesamten Betrieb erfüllt sein müssen, damit
Direktzahlungen ausgerichtet werden.</p>
<p><em>Oberbegriff</em>: Programm</p></td>
</tr>
</tbody>
</table>

</div>

# Anhang D - Änderungen gegenüber der Vorversion

Dies ist die erste Version des Standards. Der Standard ersetzt die
frühere Kurzbeschreibung «Dieser Standard soll dabei helfen, Begriffe
und Daten im öffentlich-rechtlichen und privatrechtlichen Bereich des
landwirtschaftlichen Kontrollwesens zu harmonisieren, so dass
Kontrolldaten besser ausgetauscht beziehungsweise wiederverwendet werden
können.»

# Anhang E - Abbildungsverzeichnis

# Anhang F - Tabellenverzeichnis
