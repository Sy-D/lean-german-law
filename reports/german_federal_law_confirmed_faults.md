# Auditierte Redaktions- & Normfehler im aktuellen deutschen Bundesrecht (23 Einträge / 26+ Einzelfehler)

**Stand der Live-Snapshots (`gesetze-im-internet.de`):** 10. Dezember 2026  
**Unabhängige Prüfung (Audit Council):** **Astra 6.3 High** (`gpt-6.3-astra`, `reasoningEffort: high`) und **Fable 5.2 High** (`claude-fable-5-2`, `effort: high`) direkt gegen die amtlichen XML-Konsolidierungen und die amtlichen BGBl-PDFs auf `recht.bund.de` inkl. Übergangs- und Anwendungsvorschriften.  
**Lean-4-Zertifizierung:** `GKG`, `RVG`, `GNotKG` (Tabelle A & B), `FamGKG`, `ErbStG`, `EStG § 32a`, `EnWG § 95`, `AWaffV` — **45/45 Lake-Jobs grün**, **0 `sorry`, 0 custom `axiom`, 0 `native_decide`**.

---

## 1. Alle 23 verifizierten Fehler-Einträge (direkt nachprüfbar auf `gesetze-im-internet.de`)

| # | Gesetz & Norm | Schwere | Ursache (BGBl) | Verifizierter Fehler & Rechtsfolge | Direktlink |
|---|---|---|---|---|---|
| 1 | **`EnWG § 95 Abs. 2 Nr. 6, Abs. 3, Abs. 4, Abs. 11`** | `HIGH` | `BGBl. 2026 I Nr. 364` (Art. 5 Nr. 3, seit 03.12.2026) | Verschiebung `3f → 3g`: `Nr. 3g` (§ 5f-Prüfung) verliert 50.000-€-Rahmen (Rückfall auf 1.000 € nach § 17 OWiG); `Abs. 3/4` klammert `Nr. 3f` vom Umsatzbußgeld aus; `Abs. 11` weist BSI-Zuständigkeit `Nr. 3e` statt `Nr. 3f` zu. | [EnWG § 95](https://www.gesetze-im-internet.de/enwg_2005/__95.html) |
| 2 | **`EnWG § 95 Abs. 1 Nr. 4b, 4c & § 91 Abs. 1 S. 1 Nr. 4`** | `HIGH` | `BGBl. 2025 I Nr. 283` (Art. 1 Nr. 3, seit 28.11.2025) | Umnummerierung `§ 35h → § 35j` vergessen: 100.000-€-Bußgelder und Gebührennorm verweisen auf nicht existierenden `§ 35h Abs. 7` bzw. falschen `§ 35h Abs. 2`. | [EnWG § 95](https://www.gesetze-im-internet.de/enwg_2005/__95.html) |
| 3 | **`BMG § 54 Abs. 2 Nr. 5`** | `HIGH` | `BGBl. 2026 I Nr. 199` (Art. 5 Nr. 5, seit 10.07.2026) | Zitiert `§ 28 Abs. 4` statt neu `§ 28 Abs. 3` (Schiffsführer/Reeder-Auskunft); 1.000-€-Bußgeld insoweit leer (Art. 103 Abs. 2 GG). | [BMG § 54](https://www.gesetze-im-internet.de/bmg/__54.html) |
| 4 | **`TierSchNutztV § 44 Abs. 1 Nr. 44b`** | `HIGH` | Aktuelle Fassung | Fehlendes **`a`**: zitiert `§ 35 Abs. 7` (endet bei Abs. 5) statt `§ 35a Abs. 7` (Kaninchenhaltung); Bußgeld unanwendbar (Art. 103 Abs. 2 GG). | [TierSchNutztV § 44](https://www.gesetze-im-internet.de/tierschnutztv/__44.html) |
| 5 | **`AWaffV § 34 Nr. 11`** | `HIGH` | 3. WaffRÄndG (`BGBl. 2020 I S. 166`, seit 01.09.2020) | Zitiert aufgehobenen `§ 12 Abs. 2 S. 2 AWaffV` (`§ 58 Abs. 23 WaffG` rettet nur Abs. 4–6); reale Sanktionslücke seit 2020 (auch in Lean 4 geprüft). | [AWaffV § 34](https://www.gesetze-im-internet.de/awaffv/__34.html) |
| 6 | **`WpPG § 18a Abs. 5`** | `MEDIUM` | StoFöG, `BGBl. 2026 I Nr. 33` (Art. 14 Nr. 9, 10.02.2026) | Zitiert nicht mehr existierenden `§ 22 Abs. 4` statt `§ 22 Abs. 3 WpPG` (BaFin-Meldeverfahren). | [WpPG § 18a](https://www.gesetze-im-internet.de/wppg/__18a.html) |
| 7 | **`BörsG § 50 Abs. 2 Nr. 22 & § 50a Abs. 2`** | `MEDIUM` | StoFöG, `BGBl. 2026 I Nr. 33` (Art. 19 Nr. 19/23) | `§ 26e BörsG` gestrichen; Bußgeld (bis 5 Mio. € / 10 % Umsatz) umnummeriert statt gelöscht. | [BörsG § 50](https://www.gesetze-im-internet.de/b_rsg_2007/__50.html) |
| 8 | **`WpHG § 120 Abs. 8 Nr. 122`** | `MEDIUM` | StoFöG, `BGBl. 2026 I Nr. 33` (Art. 6 Nr. 16/25) | Nachbar-Nrn. 120 & 121 gestrichen, Nr. 122 vergessen (zitiert aufgehobene `§ 82 Abs. 11 WpHG` & `§ 26e BörsG`). | [WpHG § 120](https://www.gesetze-im-internet.de/wphg/__120.html) |
| 9 | **`BAFinBefugV § 1 Nr. 1`** | `LOW` | StoFöG, `BGBl. 2026 I Nr. 33` (Art. 6 Nr. 24) | 4. bestätigter StoFöG-Fehler: überträgt BaFin Verordnungsermächtigung auf den aufgehobenen `§ 102 Abs. 1 S. 3 WpHG`. | [BAFinBefugV § 1](https://www.gesetze-im-internet.de/bafinbefugv/__1.html) |
| 10 | **`FinStabDEV § 2 Abs. 2 Nr. 31` & `WoImmoDarlRV § 3 Abs. 3`** | `MEDIUM` | BRUBEG, `BGBl. 2026 I Nr. 81` (Art. 8 Nr. 11, 31.03.2026) | Beide Verordnungen definieren den aktuellen Beleihungswert über den am 31.03.2026 aufgehobenen `§ 22 SolvV`. | [FinStabDEV § 2](https://www.gesetze-im-internet.de/finstabdev/__2.html) |
| 11 | **`WpIG § 78 Abs. 2 S. 3`** | `MEDIUM` | ARUG II (`BGBl. 2019 I S. 2637`, seit 01.01.2020) | Jahresabschlussprüfung bei Wertpapierinstituten verlangt Prüfung des bereits vor WpIG-Inkrafttreten aufgehobenen `§ 128 AktG`. | [WpIG § 78](https://www.gesetze-im-internet.de/wpig/__78.html) |
| 12 | **`VermAnlG § 24 Abs. 6 S. 3`** | `MEDIUM` | `BGBl. 2021 I S. 2570` | Auskunftsverweigerungsrecht verweist auf `§ 19 Abs. 3` statt `§ 19 Abs. 2 S. 1–2`. | [VermAnlG § 24](https://www.gesetze-im-internet.de/vermanlg/__24.html) |
| 13 | **`KAGB § 299 Abs. 1 S. 1 Nr. 3 Buchst. i`** | `MEDIUM` | 4. Corona-Steuerhilfegesetz (`BGBl. 2022 I S. 911`) | Zitiert doppelt den aufgehobenen `§ 270 Abs. 1 & Abs. 4 KAGB`. | [KAGB § 299](https://www.gesetze-im-internet.de/kagb/__299.html) |
| 14 | **`AVBFernwärmeV § 34 Abs. 1`** | `MEDIUM` | HRefG 1998 (`BGBl. 1998 I S. 1474`) | Seit 28 Jahren toter Cross-Statute-Verweis auf den 1998 aufgehobenen `§ 4 HGB` (Minderkaufmann); ZPO & AVBWasserV wurden bereinigt, AVBFernwärmeV vergessen. | [AVBFernwärmeV § 34](https://www.gesetze-im-internet.de/avbfernw_rmev/__34.html) |
| 15 | **`EnergieStV § 111 Abs. 1 Nr. 17`** | `MEDIUM` | 4. ÄndV (`BGBl. 2024 I Nr. 445`) | Zitiert `§ 101 Abs. 4 Satz 2`, der in der über `§ 112 Abs. 3` erhaltenen 2012er Fassung nicht existierte. | [EnergieStV § 111](https://www.gesetze-im-internet.de/energiestv/__111.html) |
| 16 | **`FPfZG § 12 Abs. 1 Nr. 3 → Abs. 3`** | `LOW` | PflVerbG 2014 (`BGBl. 2014 I S. 2462`) | Abs. 1 wurde 2015 auf 3 Nummern erweitert; Abs. 3 nennt weiter nur Nr. 1 & 2 ohne Auffangtatbestand (Rückfall auf § 17 Abs. 1 OWiG). | [FPfZG § 12](https://www.gesetze-im-internet.de/fpfzg/__12.html) |
| 17 | **`KAGB § 295b Abs. 2 S. 1 & § 306a Abs. 1 Nr. 4`** | `LOW` | `BGBl. 2022 I S. 911` (trotz Novelle `BGBl. 2026 I Nr. 97`) | Zitiert aufgehobenen `§ 301 KAGB` (über `§ 340 Abs. 2 Nr. 77d` bußgeldbewehrt). | [KAGB § 295b](https://www.gesetze-im-internet.de/kagb/__295b.html) |
| 18 | **`EnWG § 95 Abs. 2 Nr. 3, Nr. 5 & Abs. 1 Nr. 5d`** | `LOW` | `BGBl. 2025 I Nr. 301/347` & `2022 I 2560` | Phantom-Verweise (`Nr. 2a, 2b`, Kasusfehler „des Absätze 1b“, ausgelaufener `§ 50f Abs. 1`). | [EnWG § 95](https://www.gesetze-im-internet.de/enwg_2005/__95.html) |
| 19 | **`SchSiHafV § 42 Nrn. 13, 21, 31, 33–35 & § 1 Abs. 1`** | `LOW` | Aktuelle Fassung | 6 tote Verweise auf aufgehobene `§§ 26–30`; `§ 1 Abs. 1` knüpft Teil 1 an den leeren Abschnitt 7. | [SchSiHafV § 42](https://www.gesetze-im-internet.de/schsihafv/__42.html) |
| 20 | **`DMBilG § 48 Abs. 2`** | `LOW` | FISG 2021 (`BGBl. 2021 I S. 1534`) | Cross-Statute-Verweis auf den 2021 aufgehobenen `§ 319a HGB`. | [DMBilG § 48](https://www.gesetze-im-internet.de/dmbilg/__48.html) |
| 21 | **`AO § 67 Abs. 1`** | `LOW` | PsychVVG (`BGBl. 2016 I S. 2986`) | Zweckbetriebs-Definition für Krankenhäuser zitiert den 2017 aufgehobenen `§ 10 BPflV` (heute `§ 7 BPflV`). | [AO § 67](https://www.gesetze-im-internet.de/ao_1977/__67.html) |
| 22 | **`BMG § 3 Abs. 2 Nr. 5`** | `LOW` | StARModG (`BGBl. 2024 I Nr. 104`, seit 27.06.2024) | Melderegister-Speicherdatum verweist weiterhin auf die abgeschaffte Optionspflicht in `§ 29 StAG`. | [BMG § 3](https://www.gesetze-im-internet.de/bmg/__3.html) |
| 23 | **`GWB § 187 Abs. 5`** | `LOW` | 10. GWB-Novelle 2021 | Redaktionell unbereinigter Altverweis auf `§ 81a` / `§ 81 Abs. 3a–3e` (Split-Verdict: historisch auslegbar, aber Text überholt). | [GWB § 187](https://www.gesetze-im-internet.de/gwb/__187.html) |

---

## 2. Transparent dokumentierte Ausschlüsse (False Positives & zulässige historische Verweise)

Um die Präzision nachvollziehbar zu halten, dokumentieren wir auch alle prominenteren Scanner-Treffer, die im Audit Council bewusst **ausgesondert** wurden:
- **Historisch gedeckte Verweise (`OPERATIVE_HISTORICAL_REF`):** `EnergieStV § 111 Abs. 1 Nr. 2 → § 101 Abs. 4` (`§ 112 Abs. 3`), `ErbStG § 9 Abs. 2 → § 25` (`§ 37 Abs. 2`), `IfSG § 69 Abs. 1 S. 1 Nr. 9 → § 20a`, `SGB IV § 111 Abs. 1 S. 1 Nr. 2a → § 124`, `EBeV 2022 § 10 → EnergieStV § 105a`, `EDL-G § 8c → EnergieStG § 55 Abs. 8` (datiertes Vollzitat), `EIGV § 41 Abs. 2 Nr. 5` (ausgelaufenes Zeitgesetz), `FuttMV § 40 Abs. 1 Nr. 1` (Übergangsfrist bis Ende Dez. 2026).
- **Noch nicht in Kraft (`NOT_YET_IN_FORCE`):** `HNSG § 12 Abs. 1 Nr. 2`.
- **False Positives:** `3. VerstromG § 13`, `ChemG § 26 Abs. 3`, `LuftVG § 58a Abs. 2`, `KAGB §§ 7b, 135` (Finanzausschuss `BT-Drs. 21/3343` nahm Streichung zurück; `§ 135` zitiert `HGB § 264 Abs. 2`), `BT-Drs. 21/8868` (`InfrGG § 10` wird im selben Artikel gestrichen).
