# ErbStG + EStG § 32a Pilot — Auditiertes Ergebnis, Telemetrie & Extrapolation

**Snapshots (gepinnt mit SHA-256):**
- `ErbStG`: `gesetze-im-internet.de/erbstg_1974/xml.zip` (Stand: 10.08.2026)
- `EStG § 32a (VZ 2026)`: `gesetze-im-internet.de/estg/xml.zip` (Stand: 09.12.2026)

**Toolchain:** Lean 4 (`v4.36.0`, Lake `5.0.0`, ohne Mathlib) + Python 3.12 + Z3 (`5.5.0`)  
**Unabhängige Adversarial Audits:** Durchgeführt durch **Astra High** (`gpt-6.2-astra`, `reasoningEffort: high`) **und Fable High** (`claude-fable-5-2`, `effort: high`) gegen die gepinnten Original-XMLs und die kompilierten Dateien auf Disk; alle kritischen und wesentlichen Funde aus beiden Audits wurden behoben und re-verifiziert.

---

## 1. Gemessene & re-verifizierte Pilot-Ergebnisse

| Komponente | Ergebnis | Zeit |
|---|---|---|
| `ErbStG` XML-Fetch & Parsing (`scripts/fetch_erbstg.py`) | 54 Normen (44 aktiv, 3 weggefallen, 7 Struktur), 192 Absätze, 137.739 Zeichen | **0,35 s** |
| Layer-1-Audit (`scripts/layer1_audit.py`) | 455 Zitate (351 intern, 104 extern), **50,0 %** (22/44) der aktiven `ErbStG`-§§ rechnerisch/gemischt (Whole-Word-Regex) | **0,045 s** |
| Lean-4-Beweise & Binary (`lean/GermanLaw/`) | **11 Theoreme** (`ErbStG` + `EStG § 32a`) + kompiliertes `germanlaw_eval`-Binary; **0 `sorry`, 0 custom `axiom`, 0 `native_decide`** | **1,40 s** (Proofs) / **4,49 s** (inkl. Binary) |
| Z3 SMT + Echtes Lean-Binary Differential-Orakel (`scripts/z3_audit_and_benchmark.py`) | **1.200/1.200 (100 %)** `ErbStG § 19` (Lean-Binary vs. Lexifina `DeGlobal`); **500/500 (100 %)** `EStG § 32a` (Lean-Binary vs. `Decimal`); 4 Property-Checks + 4 Differential-/Sanity-Checks bestanden | **0,35 s** |

---

## 2. Verifizierte Befunde (sauber nach Evidenzklasse getrennt)

1. **`proved_sound` (Lean 4 + Z3) — `ErbStG § 19 Abs. 1 + Abs. 3`:**  
   Universell bewiesen für *alle* Erwerbe (`x ≤ y`): monoton nicht-fallend; für alle auf volle 100 € abgerundeten Werte überschreitet die Grenzsteuer nirgendwo **75 %**. Ohne `§ 19 Abs. 3` entsteht bei `6.000.000 € → 6.000.100 €` (Stkl. III) ein bewiesener **+1.200.050 €-Steuersprung** (mit Härteausgleich: **+75 €**). *(Hinweis aus Audit: Durch die 100-€-Abrundung nach § 10 Abs. 1 S. 6 löst der Schritt `6.000.099 € → 6.000.100 €` für +1 € weiterhin +75 € Steuer aus.)*
2. **`proved_sound` (Lean 4 + Decimal-Orakel) — `EStG § 32a Abs. 1 & Abs. 5` (VZ 2026):**  
   Alle 4 Tarifzonen-Übergänge (`12.348/12.349`, `17.799/17.800`, `69.878/69.879`, `277.825/277.826`) und universelle Monotonie über alle ganzzahligen Einkommen in Lean 4 bewiesen; 100 % Deckung mit unabhängiger `Decimal`-Referenz.
3. **`proved_discontinuity` (Lean 4 + Z3) — `ErbStG § 13c Abs. 1 Satz 2`:**  
   Bei der Optionsverschonung (100 % Basis) fällt der Verschonungsabschlag beim Schritt `89.999.999 € → 90.000.000 €` (+1 €) sprunghaft von **15 % auf 0 %** (bei 30 % Stkl. I entspricht das illustrativ bis zu +4,05 Mio. € Mehrsteuer; Antrag, Vorschenkungen nach § 13c Abs. 2 und Veranlagung liegen außerhalb des reinen Prozentsatz-Theorems). Die Regelverschonung (85 %) hat zwar 85 diskrete 1-Prozentpunkt-Stufen (je 750.000 € ab 26 Mio. €), erreicht aber bereits bei `89.750.000 €` die `0 %` und hat daher **keinen zusätzlichen 15-Prozentpunkte-Sprung bei 90 Mio. €**.
4. **Korrigierter Layer-1-Fehlalarm (`historical_operative_reference`, kein Gesetzesfehler):**  
   `§ 9 Abs. 2 ErbStG` zitiert `§ 25 Abs. 1 Buchstabe a`, obwohl `§ 25` heute `(weggefallen)` ist. **Audit-Befund (Astra High):** `§ 37 Abs. 2 Satz 1 ErbStG` ordnet ausdrücklich die Weitergeltung von `§ 25` i. d. F. 1974 für Altfälle vor dem **31. August 1980** an. Es handelt sich daher um einen **operativen historischen Verweis**, keinen Redaktionsfehler.

---

## 3. Behobene Funde aus beiden Adversarial Audits (Astra High & Fable High)

| Quelle & Schweregrad | Audit-Befund | Behebung |
|---|---|---|
| **Fable · CRITICAL** | Substring-Matching (`k in text`) zählte `"Europäisch..."` als `"Euro"` und `"Tarifvertrag"` als `"Tarif"` → 42 % Inflation in der 50-Gesetze-Stichprobe (14,3 % statt real ~7–8 %). | Umstellung auf Whole-Word-Regex (`\b...\b`) in `layer1_audit.py` + kompletter Re-Run von `sample_bundesrecht_50.py` (**7,4 %** der §§, ~3.938 hochgerechnet). |
| **Astra · CRITICAL** | `z3_audit_and_benchmark.py` markierte jedes nicht-`sat`-Ergebnis (auch `unknown`) als `UNSAT_VERIFIED`. | Explizite Prüfung auf `z3.unsat`; `unknown` liefert jetzt `UNKNOWN_INCONCLUSIVE`. |
| **Astra · MAJOR** | `§ 15 Abs. 1` Stkl. II Nr. 7 (`Lebenspartner einer aufgehobenen Lebenspartnerschaft`) fehlte in `Verhaeltnis`. | In `Types.lean` & `Rules.lean` ergänzt + Regressionstest in `Theorems.lean`. |
| **Astra + Fable · MAJOR** | `§ 17 Abs. 2` Alters-Off-by-One (5 Jahre 6 Monate → 52.000 € statt 41.000 €); Default `:= false` im neuen `Kindesalter` reproduzierte den Fehler bei Auslassung. | Exakter Typ `Kindesalter` **ohne** Default (`ueberVollendetesJahrHinaus : Bool` Pflichtfeld) + Regressionstest. |
| **Astra + Fable · MAJOR** | Differential-Orakel lief nur in Python; `F8` mutierte `option100` statt `regel85`; „8/8 Recall“ vermischte Property- und Differential-Checks. | Kompiliertes Lean-4-Binary (`germanlaw_eval`, mit explizitem Fehler bei ungültiger Stkl.) gegen 1.200 `ErbStG`- + 500 `EStG`-Fälle; `F8` mutiert `regel85`; ehrliche Trennung im Bericht. |
| **Astra · MAJOR** | `§ 9 Abs. 2 → § 25 Abs. 1 Buchst. a` war als möglicher Dangling-Ref-Fehler eingestuft. | Korrigiert als operativer historischer Verweis (`§ 37 Abs. 2 S. 1`, Altfälle vor 31.08.1980). |
| **Fable · MAJOR** | Regelverschonung (`§ 13c`) hat 85 diskrete 1-Prozentpunkt-Stufen („kein Sprung“ war unpräzise); `AxiomCheck` war nicht Teil des Default-Builds; veraltete Reports auf Disk. | Formulierung präzisiert (kein *zusätzlicher* 15-Punkte-Sprung bei 90 Mio. €); `AxiomCheck` in `GermanLaw.lean` aufgenommen; alle Reports frisch neu generiert. |
| **Astra + Fable · MINOR** | `Art.`-Normen fehlten in `classify_norm`; `"Anwendungsbereich"` fälschlich als Übergangsrecht markiert; totes `vorherigeGrenzeUndSatz`; `10_workers`-Label. | Alles bereinigt (`layer1_audit.py`, `Rules.lean`, `sample_bundesrecht_50.py`). |

---

## 4. Kalibrierte Hochrechnung auf das gesamte deutsche Bundesrecht

**Empirische 50-Pakete-Stichprobe (Re-Run mit Whole-Word-Regex)** (`scripts/sample_bundesrecht_50.py`, 50/50 erfolgreich, 0 Fehler, `11,91 s` bei **2 Workern**):
- **Stichprobenanteil (Whole-Word-Heuristik):** **32 / 435 = 7,4 %** der gezählten aktiven `§`/`Art.`-Paragraphen (**154 / 1.009 = 15,3 %** der `<P>`-Absätze). *(Hinweis aus Fable-Audit: Selbst von diesen 7,4 % entfällt ein erheblicher Teil auf Prüfungs-Gewichtungen in Ausbildungsverordnungen; zudem ist der Zitations-Split außerhalb des Steuerrechts noch unvollständig.)*
- **Populations-Hinweis:** Hochgerechnet auf alle 6.153 Pakete in `gii-toc.xml` ergibt die Stichprobe **~53.531** gezählte `§`/`Art.`-Knoten (SE ~10.800, 95 %-CI ca. 32k–75k), davon **~3.938** Keyword-Treffer (~224 MB XML). Bezogen auf die breitere amtliche BMJ-Statistik (**96.876 Einzelnormen**, Stand 24.05.2024) entsprechen ~7–10 % ca. **7.000 – 10.000 formalisierbaren Einzelnormen** — **deutlich kompakter als ursprünglich geschätzt (15–20 %)**!
- **Zeit & Kosten:**
  - **Layer 1 Voll-Korpus (6.153 Pakete):** Download + Audit **~24 Min.** (bei 2 höflichen Workern), ~0 USD LLM-Kosten; Hauptarbeit sind 2–3 Wochen Parser-Feinschliff (allgemeine Gesetzesnamen-Erkennung statt Steuer-Whitelist, Mehrfachverweise, historische Verweise).
  - **Layer 2 Steuer-Cluster** (`ErbStG`, `EStG`, `KStG`, `GewStG`, `BewG`, `AO`-Fristen): Lean-4-Build + Z3 im Sekunden-/Minutenbereich; ~50–150 USD LLM-Kosten; 4–6 Wochen Engineering + juristisches Review.
  - **Layer 2 Bundesrecht (gezielt auf ~4.000–10.000 geeignete Normen):** ~1.500–3.000 USD LLM-Kosten; eigentlicher Engpass bleibt die **juristische Endprüfung** jedes veröffentlichten Fundes.
