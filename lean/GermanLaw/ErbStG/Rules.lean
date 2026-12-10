import GermanLaw.ErbStG.Types

/-!
# ErbStG Core Statutory Rules

Executable, axiom-free Lean 4 definitions of:
- § 10 Abs. 1 Satz 6 (rounding down to full 100 EUR)
- § 13c Abs. 1 (tapering of business asset relief above 26M EUR)
- § 15 Abs. 1 (tax classes I, II, III)
- § 16 Abs. 1 (personal allowances)
- § 17 Abs. 1–2 (special maintenance allowance)
- § 19 Abs. 1 & Abs. 3 (tax rate table & Härteausgleich)
-/

namespace GermanLaw.ErbStG

/-- § 15 Abs. 1 ErbStG: Tax class determined by relationship and acquisition type. -/
def steuerklasse (art : Erwerbsart) (v : Verhaeltnis) : Steuerklasse :=
  match art with
  | .zweckzuwendung => .III
  | .vonTodesWegen =>
    match v with
    | .ehegatteOderLebenspartner
    | .kindOderStiefkind
    | .kindVerstorbenenKindes
    | .enkelLebendenKindes
    | .uebrigerAbkoemmling
    | .elternOderVoreltern => .I
    | .geschwister
    | .neffeOderNichte
    | .stiefeltern
    | .schwiegerkind
    | .schwiegereltern
    | .geschiedenerEhegatte
    | .lebenspartnerAufgehobenerLebenspartnerschaft => .II
    | .uebrigerErwerber => .III
  | .schenkung =>
    match v with
    | .ehegatteOderLebenspartner
    | .kindOderStiefkind
    | .kindVerstorbenenKindes
    | .enkelLebendenKindes
    | .uebrigerAbkoemmling => .I
    | .elternOderVoreltern
    | .geschwister
    | .neffeOderNichte
    | .stiefeltern
    | .schwiegerkind
    | .schwiegereltern
    | .geschiedenerEhegatte
    | .lebenspartnerAufgehobenerLebenspartnerschaft => .II
    | .uebrigerErwerber => .III

/-- § 16 Abs. 1 ErbStG: Personal allowance in Euro (unlimited tax liability). -/
def persoenlicherFreibetragEuro (art : Erwerbsart) (v : Verhaeltnis) : Nat :=
  match art with
  | .zweckzuwendung => 20000
  | _ =>
    match v with
    | .ehegatteOderLebenspartner => 500000
    | .kindOderStiefkind => 400000
    | .kindVerstorbenenKindes => 400000
    | .enkelLebendenKindes => 200000
    | .uebrigerAbkoemmling => 100000
    | .elternOderVoreltern =>
      match art with
      | .vonTodesWegen => 100000  -- Steuerklasse I Nr. 4 -> § 16 Abs. 1 Nr. 4
      | _ => 20000                -- Steuerklasse II Nr. 1 -> § 16 Abs. 1 Nr. 5
    | _ => 20000

/-- Helper: age `a` is at most `n` exact years (e.g., `5 Jahre, 0 Tage` ≤ 5, `5 Jahre + 1 Tag` > 5). -/
def alterHoechstensJahre (a : Kindesalter) (n : Nat) : Bool :=
  a.vollendeteJahre < n || (a.vollendeteJahre == n && !a.ueberVollendetesJahrHinaus)

/-- § 17 Abs. 1–2 ErbStG: Special maintenance allowance (only for acquisitions on death). -/
def versorgungsfreibetragBasisEuro (art : Erwerbsart) (v : Verhaeltnis) (alterKind : Option Kindesalter) : Nat :=
  match art with
  | .vonTodesWegen =>
    match v with
    | .ehegatteOderLebenspartner => 256000
    | .kindOderStiefkind =>
      match alterKind with
      | none => 0
      | some a =>
        if alterHoechstensJahre a 5 then 52000
        else if alterHoechstensJahre a 10 then 41000
        else if alterHoechstensJahre a 15 then 30700
        else if alterHoechstensJahre a 20 then 20500
        else if a.vollendeteJahre < 27 then 10300  -- "bis zur Vollendung des 27. Lebensjahres"
        else 0
    | _ => 0
  | _ => 0

/-- § 17 Abs. 1 S. 2 & Abs. 2 S. 2 ErbStG: Reduced by capitalized tax-free pension benefits. -/
def versorgungsfreibetragEuro (s : Sachverhalt) : Nat :=
  versorgungsfreibetragBasisEuro s.erwerbsart s.verhaeltnis s.alterKind - s.versorgungsbezuegeKapitalwertEuro

/-- § 10 Abs. 1 Satz 6 ErbStG: Round taxable acquisition down to full 100 Euro. -/
def abrunden100 (euro : Nat) : Nat :=
  (euro / 100) * 100

/-- § 19 Abs. 1 ErbStG: Statutory tax rate in whole percent for rounded taxable acquisition `b` (in Euro). -/
def steuersatzProzent (cl : Steuerklasse) (b : Nat) : Nat :=
  match cl with
  | .I =>
    if b ≤ 75000 then 7
    else if b ≤ 300000 then 11
    else if b ≤ 600000 then 15
    else if b ≤ 6000000 then 19
    else if b ≤ 13000000 then 23
    else if b ≤ 26000000 then 27
    else 30
  | .II =>
    if b ≤ 75000 then 15
    else if b ≤ 300000 then 20
    else if b ≤ 600000 then 25
    else if b ≤ 6000000 then 30
    else if b ≤ 13000000 then 35
    else if b ≤ 26000000 then 40
    else 43
  | .III =>
    if b ≤ 6000000 then 30
    else 50

/--
Raw tax in **Euro-Cents** under § 19 Abs. 1 (before § 19 Abs. 3 Härteausgleich).
Since `b` is a multiple of 100 Euro (`b = 100 * k`), `b * rate% = k * rate` Euro = `b * rate` Cents!
No division/rounding loss occurs at all when working in Cents.
-/
def steuerOhneHaerteausgleichCent (cl : Steuerklasse) (erwerbEuro : Nat) : Nat :=
  let b := abrunden100 erwerbEuro
  b * steuersatzProzent cl b

/-- Exact § 19 Abs. 3 capped tax formula on a single bracket (in Euro-Cents). -/
def bandFormelCent (rate limit prevRate capFactor b : Nat) : Nat :=
  Nat.min (b * rate) (limit * prevRate + (b - limit) * capFactor)

/--
Core § 19 Abs. 1 + Abs. 3 tariff on an already-rounded taxable acquisition `b` (in Euro),
returning tax in Euro-Cents.
-/
def steuerAufGerundetCent (cl : Steuerklasse) (b : Nat) : Nat :=
  match cl with
  | .I =>
    if b ≤ 75000 then b * 7
    else if b ≤ 300000 then bandFormelCent 11 75000 7 50 b
    else if b ≤ 600000 then bandFormelCent 15 300000 11 50 b
    else if b ≤ 6000000 then bandFormelCent 19 600000 15 50 b
    else if b ≤ 13000000 then bandFormelCent 23 6000000 19 50 b
    else if b ≤ 26000000 then bandFormelCent 27 13000000 23 50 b
    else bandFormelCent 30 26000000 27 50 b
  | .II =>
    if b ≤ 75000 then b * 15
    else if b ≤ 300000 then bandFormelCent 20 75000 15 50 b
    else if b ≤ 600000 then bandFormelCent 25 300000 20 50 b
    else if b ≤ 6000000 then bandFormelCent 30 600000 25 50 b
    else if b ≤ 13000000 then bandFormelCent 35 6000000 30 75 b
    else if b ≤ 26000000 then bandFormelCent 40 13000000 35 75 b
    else bandFormelCent 43 26000000 40 75 b
  | .III =>
    if b ≤ 6000000 then b * 30
    else bandFormelCent 50 6000000 30 75 b

/--
Tax in **Euro-Cents** under § 19 Abs. 1 + Abs. 3 (Härteausgleich).
- If `rate ≤ 30%`: excess above previous limit is capped at 50% (`excess * 50` Cents).
- If `rate > 30%`: excess above previous limit is capped at 75% (`excess * 75` Cents).
Since `b` and `limit` are multiples of 100 Euro, `50%` and `75%` of `(b - limit)` are exact integers in Euro (and Cents).
-/
def steuerMitHaerteausgleichCent (cl : Steuerklasse) (erwerbEuro : Nat) : Nat :=
  steuerAufGerundetCent cl (abrunden100 erwerbEuro)

/--
§ 13c Abs. 1 ErbStG: Business asset relief percentage (0..100) for favored business wealth `w` (in Euro).
- Up to 26,000,000 EUR: full base relief (85% for `regel85`, 100% for `option100`).
- Above 26,000,000 EUR: minus 1 percentage point per full 750,000 EUR above 26,000,000 EUR.
- § 13c Abs. 1 Satz 2: For `option100` (§ 13a Abs. 10), from 90,000,000 EUR onwards, relief is 0%.
-/
def verschonungsabschlagProzent (art : Verschonungsart) (vermoegenEuro : Nat) : Nat :=
  match art with
  | .regel85 =>
    if vermoegenEuro ≤ 26000000 then 85
    else
      let steps := (vermoegenEuro - 26000000) / 750000
      85 - steps
  | .option100 =>
    if vermoegenEuro ≤ 26000000 then 100
    else if vermoegenEuro ≥ 90000000 then 0
    else
      let steps := (vermoegenEuro - 26000000) / 750000
      100 - steps

end GermanLaw.ErbStG
