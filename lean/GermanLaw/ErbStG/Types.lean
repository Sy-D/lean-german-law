/-!
# ErbStG Core Types

Statutory domain types for the German Inheritance and Gift Tax Act
(Erbschaftsteuer- und Schenkungsteuergesetz — ErbStG).
Pinned snapshot: `gesetze-im-internet.de/erbstg_1974/xml.zip` (2026-08-10).

All monetary amounts are represented as exact integers (Euro or Cent).
No floating-point or `Real` arithmetic is used.
-/

namespace GermanLaw.ErbStG

/-- Tax classes according to § 15 Abs. 1 ErbStG. -/
inductive Steuerklasse where
  | I
  | II
  | III
  deriving DecidableEq, Repr

/-- Acquisition type according to § 1 Abs. 1 ErbStG. -/
inductive Erwerbsart where
  | vonTodesWegen
  | schenkung
  | zweckzuwendung
  deriving DecidableEq, Repr

/-- Personal relationship categories according to § 15 Abs. 1 & § 16 Abs. 1 ErbStG. -/
inductive Verhaeltnis where
  | ehegatteOderLebenspartner
  | kindOderStiefkind
  | kindVerstorbenenKindes
  | enkelLebendenKindes
  | uebrigerAbkoemmling
  | elternOderVoreltern
  | geschwister
  | neffeOderNichte
  | stiefeltern
  | schwiegerkind
  | schwiegereltern
  | geschiedenerEhegatte
  | lebenspartnerAufgehobenerLebenspartnerschaft
  | uebrigerErwerber
  deriving DecidableEq, Repr

/--
Exact child age representation for § 17 Abs. 2 ErbStG:
`ueberVollendetesJahrHinaus = true` means strictly older than `vollendeteJahre`
(e.g., 5 years and 1 day -> `vollendeteJahre := 5, ueberVollendetesJahrHinaus := true`,
which falls into "mehr als 5 bis zu 10 Jahren" = 41,000 EUR, NOT "bis zu 5 Jahren").
-/
structure Kindesalter where
  vollendeteJahre : Nat
  ueberVollendetesJahrHinaus : Bool
  deriving DecidableEq, Repr

/-- Business asset relief option according to § 13a Abs. 1 / Abs. 10 & § 13c ErbStG. -/
inductive Verschonungsart where
  | regel85    -- § 13a Abs. 1 (85% base relief)
  | option100  -- § 13a Abs. 10 (100% base relief, hard cutoff at 90M EUR in § 13c Abs. 1 S. 2)
  deriving DecidableEq, Repr

/-- Minimal fact record (`Sachverhalt`) for domestic unlimited tax liability (§ 2 Abs. 1 Nr. 1). -/
structure Sachverhalt where
  erwerbsart : Erwerbsart
  verhaeltnis : Verhaeltnis
  alterKind : Option Kindesalter := none
  bereicherungEuro : Nat
  versorgungsbezuegeKapitalwertEuro : Nat := 0
  deriving DecidableEq, Repr

end GermanLaw.ErbStG
