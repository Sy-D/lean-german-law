# Doppelt auditierte Redaktions- & Normfehler im aktuellen deutschen Bundesrecht

**Stand der Live-Snapshots (`gesetze-im-internet.de`):** 10. Dezember 2026 (alle XMLs mit SHA-256 gepinnt unter `data/snapshots/live_audit/`)  
**Unabhängige Doppel-Audits:** **Astra High** (`gpt-6.2-astra`, `reasoningEffort: high`) **und Fable High** (`claude-fable-5-2`, `effort: high`) direkt gegen die gepinnten Original-XMLs inkl. Übergangs- und Anwendungsvorschriften.  
**Lean-4-Zertifizierung:** `GKG/Section34AndAnlage2.lean` + `AWaffVGenerated.lean` + `DeadFine.lean` (+ `ErbStG` + `EStG § 32a`) — **33/33 Lake-Jobs grün**, **22 nicht-triviale Theoreme**, **0 `sorry`, 0 custom `axiom`, 0 `native_decide`**.

---

## 1. Gesamturteil beider unabhängiger Judges (Astra High & Fable High)

| # | Norm / Verweis | Astra High | Fable High | Endstatus |
|---|---|---|---|---|
| 0 | **`EnWG § 95 Abs. 2 Nr. 6, Abs. 3, Abs. 4, Abs. 11` (Verschiebung `3c–3g`) + `Nr. 2a, 2b` + `Abs. 1b`** *(BGBl. 2026 I Nr. 364 vom 30.11.2026!)* | `CONFIRMED_DRAFTING_FAULT` (4/5; `5d` = `INTENTIONAL_OR_RESOLVED`) | `CONFIRMED_DRAFTING_FAULT` (`3g`, `2a/2b`, `Abs. 1b` + **3 weitere Treffer:** `Abs. 3/4` Umsatzbußgeld, `Abs. 11` BSI-Zuständigkeit!) | **Einstimmig bestätigter 10 Tage alter Bundestags-Fehler!** `30.11.2026`-Verschiebung ließ 4 Folgeverweise stehen: `Abs. 2 Nr. 6` (`3g` verliert 50.000-€-Rahmen), `Abs. 3/4` (`3b bis 3e` verliert Umsatzbußgeld für `3f`), `Abs. 11` (BSI-Zuständigkeit liegt jetzt auf `3e` statt `3f`!); plus Phantom-`2a, 2b` & weggefallener `Abs. 1b`. |
| 1 | **`EnWG § 95 Abs. 1 Nr. 4c, Nr. 4b & § 91 Abs. 1 Nr. 4 → § 35h`** *(Batch 2)* | `CONFIRMED_DRAFTING_FAULT` | `CONFIRMED_DRAFTING_FAULT` | **Einstimmig bestätigt — 3-facher Umnummerierungsfehler** nach BGBl. 2025 I Nr. 283 (Gesetz v. 25.11.2025, in Kraft 28.11.2025: `§ 35h → § 35j`; Bußgeld bis 100.000 € gefährdet). |
| 2 | **`AWaffV § 34 Nr. 11 → § 12 Abs. 2 Satz 2`** | `CONFIRMED_DRAFTING_FAULT` | `CONFIRMED_DRAFTING_FAULT` | **Einstimmig bestätigt — reale Sanktionslücke seit 01.09.2020** (`§ 58 Abs. 23 WaffG` rettet nur Abs. 4–6; in Lean 4 über 44-Knoten-XML-Graph geprüft) |
| 3 | **`EnergieStV § 111 Abs. 1 Nr. 17 → § 101 Abs. 4 Satz 2`** *(Bonus-Fund Fable High)* | *(nicht im Ursprungs-Scan)* | `CONFIRMED_DRAFTING_FAULT` *(BGBl-Endcheck empfohlen)* | **Neu entdeckter Redaktionsfehler** — verweist auf einen Satz 2, der in keiner anwendbaren Fassung existiert |
| 4 | **`GWB § 187 Abs. 5 → § 81a / § 81 Abs. 3a–3e`** *(Batch 2)* | `OPERATIVE_HISTORICAL_REF` | `CONFIRMED_DRAFTING_FAULT` *(low severity, auch Satz 1 `§ 81a → § 81e` falsch)* | **Split-Verdict (geringe Schwere)** — historisch auslegbar, aber Gesetzestext nach 10. GWB-Novelle 2021 redaktionell unbereinigt (Satz 1 + Satz 2) |
| 5 | **`EIGV § 41 Abs. 2 Nr. 5 → § 38 Abs. 3 Satz 1`** | `CONFIRMED_DRAFTING_FAULT` (heutiges Verhalten) | `OPERATIVE_HISTORICAL_REF` (Zeitgesetz § 4 Abs. 4 OWiG, heute verbraucht) | **Verbrauchtes Zeitgesetz** — heute leer; Nachfolgepflicht `§ 38a Abs. 2 S. 2` hat keine Bußgeldnorm |
| 6 | **`EnergieStV § 111 Abs. 1 Nr. 2 → § 101 Abs. 4`** | `OPERATIVE_HISTORICAL_REF` | `OPERATIVE_HISTORICAL_REF` | **Einstimmig historisch gedeckt** (`§ 112 Abs. 3 EnergieStV` für Altanträge vor 31.12.2012) |
| 7 | **`3. VerstromG § 13 Abs. 1 Nr. 6 → § 16 Abs. 2`** | `FALSE_POSITIVE` | `FALSE_POSITIVE` | **Einstimmig Fehlalarm** (keine Bußgeldnorm; `VerstromG3AbwG` seit 01.01.2025 aufgehoben) |
| 8 | **`BMG § 54 Abs. 2 Nr. 5 → § 28 Abs. 4`** *(Full 658-Flag Scan, BGBl. 2026 I Nr. 199)* | `CONFIRMED_DRAFTING_FAULT` (`HIGH`) | `CONFIRMED_DRAFTING_FAULT` (`HIGH`) | **3-fach bestätigt (`HIGH`, inkl. Opus 5.5 BGBl-Check)** — Art. 5 Nr. 5 BürokAbBMIG (v. 03.07.2026, in Kraft seit **10.07.2026**) verschob `§ 28 Abs. 4` nach **`§ 28 Abs. 3`**; `§ 54 Abs. 2 Nr. 5` (1.000 € Bußgeld) wurde vergessen. |
| 9 | **`TierSchNutztV § 44 Abs. 1 Nr. 44b → § 35 Abs. 7`** *(Full 658-Flag Scan)* | `CONFIRMED_DRAFTING_FAULT` (`HIGH`) | `CONFIRMED_DRAFTING_FAULT` (`HIGH`) | **Einstimmig bestätigt (`HIGH`)** — Tippfehler (fehlendes **`a`**): `§ 35` endet bei Abs. 5, gemeint ist **`§ 35a Abs. 7`** (Kaninchenhaltung); Bußgeld unanwendbar (Art. 103 Abs. 2 GG). |
| 10 | **`WpPG § 18a Abs. 5 → § 22 Abs. 4`** *(Finanzrecht, BGBl. 2026 I Nr. 33)* | `CONFIRMED_DRAFTING_FAULT` (`MEDIUM`) | `CONFIRMED_DRAFTING_FAULT` (`MEDIUM`) | **3-fach bestätigt (`MEDIUM`, inkl. Opus 5.5 BGBl-Check)** — Art. 14 Nr. 9 Buchst. d StoFöG (v. 04.02.2026, in Kraft seit **10.02.2026**) verschob `§ 22 Abs. 4` nach **`§ 22 Abs. 3`** (BaFin-Einreichung EU-Green-Bonds); `§ 18a Abs. 5` wurde vergessen. |
| 11 | **`VermAnlG § 24 Abs. 6 S. 3 → § 19 Abs. 3`** *(Finanzrecht, 2021)* | `CONFIRMED_DRAFTING_FAULT` (`MEDIUM`) | `CONFIRMED_DRAFTING_FAULT` (`MEDIUM`) | **Einstimmig bestätigt (`MEDIUM`)** — `BGBl. 2021 I S. 2570` verschob Auskunftsverweigerungsrecht & Belehrungspflicht von `§ 19 Abs. 3` nach **`§ 19 Abs. 2`**; `§ 24 Abs. 6 S. 3` blieb stehen. |
| 12 | **`SchSiHafV § 42 Nrn. 13, 21, 31, 33–35 → §§ 26–30`** *(Full 658-Flag Scan)* | `CONFIRMED_DRAFTING_FAULT` (`LOW`) | `CONFIRMED_DRAFTING_FAULT` (`LOW`) + **Bonus `§ 1 Abs. 1` (`MEDIUM`)** | **Einstimmig bestätigt (`LOW`)** — 6 tote Verweise auf weggefallene `§§ 26–30`. *Bonus-Fund Fable High:* `§ 1 Abs. 1` bindet Teil 1 an den leeren Abschnitt 7 → `§§ 2–25` ohne räumlichen Geltungsbereich. |
| 13 | **`FuttMV § 40 Abs. 1 Nr. 1 → § 4`** *(Full 658-Flag Scan)* | `CONFIRMED_DRAFTING_FAULT` (`LOW`) | `OPERATIVE_HISTORICAL_REF` (`LOW`, läuft Ende Dez. 2026 aus) | **Historischer Altverweis (`LOW`)** — `§ 50 Abs. 3` erhielt `§ 4 Abs. 1` für Altfälle vor 24.12.2020; mit absoluter Verjährung Ende Dez. 2026 rein kosmetisch. |
| 14 | **`ChemG § 26 Abs. 3` & `LuftVG § 58a Abs. 2`** *(Partition-Linter)* | `FALSE_POSITIVE` | `FALSE_POSITIVE` | **Einstimmig Fehlalarm** — beide Nummern existieren im XML (Parser-Bug bei `<DL><DT>` / Zeilenumbruch). |

---

## 1b. Formale Äquivalenzprüfung `GKG § 34 Abs. 1` vs. `Anlage 2` (doppelt auditiert)
- **Ergebnis (`lean/GermanLaw/GKG/Section34AndAnlage2.lean`):** Alle 7 Wertstufen-Formeln in `§ 34 Abs. 1 GKG` und alle **42 Tabellenzeilen** (`anlage2_row_count : anlage2RowsCent.length = 42`) stimmen exakt mit dem gepinnten XML (`SHA-256: 06c73578bbf30cc2...`) überein.
- **Unbedingter universeller Lean-4-Beweis (`sec34_equals_anlage2_for_all_50m_cents`):** Nach Fable-High-Audit auf die **unbedingte Form** mit explizitem Coverage-Lemma hochgerüstet: Für **jeden einzelnen Cent-Betrag `1 ≤ vCent ≤ 50_000_000`** (`0,01 €` bis `500.000,00 €`) gilt `gebuehrAnlage2Cent vCent = some (gebuehrParagraph34Cent vCent)` — **0 Fehler in der amtlichen Gebührentabelle**. *(Hinweis: Werte > 500.000 € nur Monotonie; § 34 Abs. 2 Mindestgebühr/Rundung und Gebührensatz-Multiplikatoren liegen außerhalb dieses Theorems.)*

---

## 2. Details zu den bestätigten Fehlern

### 2.1 `AWaffV § 34 Nr. 11 → § 12 Abs. 2 Satz 2` (Einstimmig bestätigt + Lean-4-bewiesen)
- **Gepinntes XML (`data/snapshots/live_audit/awaffv/BJNR212300003.xml`, SHA-256 `292f3c24a478c77d...`, Stand `11.07.2025`):**
  - `§ 34 Nr. 11 AWaffV`: *„entgegen § 12 Abs. 2 Satz 2 eine Schießstätte betreibt oder benutzt,“*
  - `§ 12 AWaffV`: **`(weggefallen)`** (aufgehoben durch 3. WaffRÄndG Art. 4c Nr. 2 zum **01.09.2020**; materielles Verbot verschoben in `§ 27a Abs. 2 S. 2 WaffG`).
- **Warum echte Sanktionslücke (nicht nur toter Verweis):**
  - Innerhalb der `AWaffV` existiert keine Übergangsvorschrift für `§ 12`.
  - Die externe Übergangsvorschrift **`§ 58 Abs. 23 WaffG`** erhält nur **`§ 12 Abs. 4 bis 6 AWaffV`** — **nicht Abs. 2**.
  - `§ 53 WaffG` enthält keinen Verweis auf `§ 27a WaffG`, und eine Analogie verbieten **Art. 103 Abs. 2 GG / § 3 OWiG**.
  - Folge: Der Weiterbetrieb/die Benutzung einer behördlich untersagten Schießstätte ist seit dem 01.09.2020 über `§ 34 Nr. 11 AWaffV` **nicht mehr bußgeldbewehrt**.
- **Lean-4-Beweis (`lean/GermanLaw/NormGraph/AWaffVGenerated.lean`, automatisch aus allen 44 XML-Normen generiert):**
  - `sec12_is_repealed`, `sec34_active_and_mentions_12`, `no_other_norm_in_awaffv_mentions_12`, `waffg58Abs23_misses_abs2`.

### 2.2 `EnergieStV § 111 Abs. 1 Nr. 17 → § 101 Abs. 4 Satz 2` (Neu entdeckt durch Fable High)
- **Gepinntes XML (`data/snapshots/live_audit/energiestv/BJNR175310006.xml`, Stand `25.09.2026`):**
  - `§ 111 Abs. 1 Nr. 17 EnergieStV`: *„entgegen § 100a Absatz 2 Satz 1, auch in Verbindung mit § 101 Absatz 4 Satz 1, oder **entgegen § 101 Absatz 4 Satz 2** eine Selbsterklärung nicht richtig oder nicht vollständig abgibt oder nicht richtig oder nicht vollständig beifügt.“*
  - `§ 101 EnergieStV`: **`(weggefallen)`** (aufgehoben zum 01.01.2025, 4. ÄndV, BGBl. 2024 I Nr. 445).
- **Warum echter Redaktionsfehler:** `§ 112 Abs. 3 EnergieStV` erhält nur die Fassung bis `31.12.2012` — in dieser hatte `§ 101 Abs. 4` aber **nur einen einzigen Satz** (`Satz 2` kam erst später für 2018–2024 hinzu, wofür es keine Übergangsklausel gibt). `§ 101 Abs. 4 Satz 2` verweist daher in keiner anwendbaren Fassung auf eine geltende Pflicht *(vor externer Veröffentlichung noch anhand BGBl. I 2011 S. 1890, BGBl. I 2013 S. 2763 und BGBl. 2024 I Nr. 445 zu bestätigen)*.
