import Main

open Lean
open Lean.Elab.Command

-- Run in the pinned upstream checkout, not in this TeX repository.
-- This is an expression-level audit, not a replacement for kernel checking.
-- Follow constants in types AND bodies; also follow inductive-family metadata
-- and recursor rules. Report unresolved names instead of silently ignoring them.
partial def exprNames (e : Expr) (s : NameSet) : NameSet :=
  match e with
  | .const n _ => s.insert n
  | .app f a => exprNames a (exprNames f s)
  | .lam _ t b _ => exprNames b (exprNames t s)
  | .forallE _ t b _ => exprNames b (exprNames t s)
  | .letE _ t v b _ => exprNames b (exprNames v (exprNames t s))
  | .mdata _ b => exprNames b s
  | .proj n _ b => exprNames b (s.insert n)
  | _ => s

def directNames (ci : ConstantInfo) : List Name := Id.run do
  let mut s := exprNames ci.type {}
  match ci with
  | .defnInfo v => s := exprNames v.value s
  | .thmInfo v => s := exprNames v.value s
  | .opaqueInfo v => s := exprNames v.value s
  | .inductInfo v =>
      for n in v.ctors do s := s.insert n
      for n in v.all do s := s.insert n
  | .ctorInfo v => s := s.insert v.induct
  | .recInfo v =>
      for n in v.all do s := s.insert n
      for r in v.rules do
        s := exprNames r.rhs (s.insert r.ctor)
  | _ => pure ()
  return s.toList

def roots : List Name :=
  [`riemannHypothesis, `riemannZeta_eq_zero_re,
   `LFunction_ne_zero_of_half_lt_re, `LFunction_eq_zero_re,
   `LFunction_eq_zero_re_of_isPrimitive]

-- A parent is stored when a node is first discovered; it is a witness path,
-- not necessarily shortest. No claim of semantic necessity from reachability.
partial def walk (env : Environment) (todo : List (Name × Name))
    (seen : NameSet) (rows missing : Array String) :
    NameSet × Array String × Array String :=
  match todo with
  | [] => (seen, rows, missing)
  | (n, parent) :: rest =>
    if seen.contains n then walk env rest seen rows missing
    else
      let seen' := seen.insert n
      let row := s!"{n}\t{parent}"
      match env.find? n with
      | none => walk env rest seen' (rows.push row) (missing.push n.toString)
      | some ci =>
        let next := (directNames ci).map (fun m => (m, n))
        walk env (next ++ rest) seen' (rows.push row) missing

run_cmd do
  let env ← getEnv
  for root in roots do
    let (_, rows, missing) := walk env [(root, root)] {} #[] #[]
    let out := "dependency-" ++ root.toString ++ ".tsv"
    liftIO <| IO.FS.writeFile out
      ("constant\tparent\n" ++ String.intercalate "\n" rows.toList ++ "\n")
    let hits := rows.filter (fun row =>
      (row.splitOn "SchwartzBruhatConvergence").length > 1)
    logInfo m!"{root}: {rows.size} reachable; {missing.size} unresolved; target hits={hits.size}"
    if !missing.isEmpty then
      liftIO <| IO.FS.writeFile (out ++ ".missing") (String.intercalate "\n" missing.toList)
    for hit in hits do logInfo hit

#print axioms riemannHypothesis
#print axioms riemannZeta_eq_zero_re
#print axioms LFunction_ne_zero_of_half_lt_re
#print axioms LFunction_eq_zero_re
#print axioms LFunction_eq_zero_re_of_isPrimitive
