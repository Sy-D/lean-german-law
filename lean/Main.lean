import GermanLaw

open GermanLaw.ErbStG GermanLaw.EStG

/--
Batch CLI evaluator for differential oracle testing directly against our compiled Lean 4 model.
Reads lines from stdin:
  erbstg19 <cl:1|2|3> <euro>   -> prints tax in Euro (Cent / 100)
  est2026 <euro>               -> prints tax in Euro
-/
def main : IO Unit := do
  let stdin ← IO.getStdin
  let content ← stdin.readToEnd
  for line in content.splitOn "\n" do
    let parts := line.trimAscii.toString.splitOn " "
    match parts with
    | ["erbstg19", clStr, valStr] =>
      let cl ← match clStr with
        | "1" => pure Steuerklasse.I
        | "2" => pure Steuerklasse.II
        | "3" => pure Steuerklasse.III
        | other => throw (IO.userError s!"Invalid Steuerklasse: {other}")
      let v := valStr.toNat!
      IO.println (steuerMitHaerteausgleichCent cl v / 100)
    | ["est2026", valStr] =>
      let v := valStr.toNat!
      IO.println (est2026 v)
    | _ => pure ()
