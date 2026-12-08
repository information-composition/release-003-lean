#!/usr/bin/env python3
"""Local source-shape and optional frozen-source fidelity checks.

This is a supplemental non-executing preflight, not the Palomar verifier.
Pass --original with the release-003/formal directory from the recorded
public commit to check the verbatim statement definitions and proof-body port.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent
ORIG_SHA = {
    "CubeInduction.lean": "40bb2b76c9bf9a6a27eb6da302cfcd68ade0bbd3b81c9fde6680d3bf02ab7eed",
    "PairRestriction.lean": "d4bc124aa0989c46ce9217da7a013d4e8cf40aa3e1994b14c8981db5ca9834bf",
    "ReleaseThree.lean": "614785ba538d51327e5014c5cfb785434d593776b23977264c45add0109df357",
}
STATEMENTS = (
    "palomar_cube_energy_le_three",
    "palomar_cube_equality",
)


def theorem_surface(text, name):
    m = re.search(r"(?m)^theorem " + re.escape(name) + r"\b" + r"[\s\S]+?(?=\s*:=\s*(?:by\b|\n))", text)
    assert m, name
    return m.group(0).strip()


def check_shape():
    paths = [
        p for p in ROOT.rglob("*")
        if p.is_file() and not ({".git", ".lake"} & set(p.relative_to(ROOT).parts))
    ]
    assert all(not p.is_symlink() for p in paths)
    bad_suffix = {".olean", ".ilean", ".a", ".bc", ".dll", ".dylib", ".o", ".obj", ".so", ".trace"}
    assert all(p.suffix not in bad_suffix for p in paths)
    lean = sorted(p for p in paths if p.suffix == ".lean")
    assert {p.name for p in lean} == {"Challenge.lean", "Solution.lean", *ORIG_SHA}
    for p in lean:
        text = p.read_text(encoding="utf-8")
        assert re.match(r"module(?:\s|$)", text)
        lines = text.count("\n") + int(bool(text) and not text.endswith("\n"))
        assert lines <= 10000
        if p.name != "Challenge.lean":
            # Project source uses no such proof terms/declarations. No claim
            # is made that this lexical check substitutes for the kernel.
            assert not re.search(r"\b(?:sorry|admit|axiom|native_decide)\b", text), p
        print(p.name, lines, "lines", p.stat().st_size, "bytes")
    challenge = (ROOT / "Challenge.lean").read_text()
    solution = (ROOT / "Solution.lean").read_text()
    assert len(challenge.splitlines()) <= 1000 and len(challenge.encode()) <= 100 * 1024
    assert challenge.count("\n  sorry\n") == 2
    imports = re.findall(r"(?m)^(?:public )?import (\S+)", challenge)
    assert len(imports) == 3 and all(x.startswith("Mathlib.") for x in imports)
    assert re.findall(r"(?m)^(?:public )?import (\S+)", solution) == ["CubeInduction"]
    for name in STATEMENTS:
        assert theorem_surface(challenge,name) == theorem_surface(solution,name)
    cfg = json.loads((ROOT / "comparator.json").read_text())
    assert cfg == {
        "challenge_module": "Challenge",
        "solution_module": "Solution",
        "theorem_names": ["CutCube."+n for n in STATEMENTS],
        "definition_names": [],
        "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
    }
    manifest=json.loads((ROOT / "lake-manifest.json").read_text())
    for package in manifest["packages"]:
        assert package["type"] == "git"
        assert re.fullmatch(r"https://github\.com/[^/?#]+/[^/?#]+", package["url"])
        assert re.fullmatch(r"[0-9a-f]{40}", package["rev"])
    mathlib=[p for p in manifest["packages"] if p["name"]=="mathlib"]
    assert len(mathlib)==1 and mathlib[0]["rev"]=="56a005855ea17e0b0958f73ec801ae140b0a1679"
    assert (ROOT / "lean-toolchain").read_text().strip() == "leanprover/lean4:v4.35.0"
    assert (ROOT / "LICENSE").is_file()
    print("PASS local module/header, pin, Challenge-import, exact wrapper-surface and lexical checks")


def normalize_old_bytes(raw):
    return raw.decode("utf-8-sig").replace("\r\n","\n")


def check_fidelity(original):
    originals = {}
    for name, sha in ORIG_SHA.items():
        b = (original / name).read_bytes()
        # Git checkout may use CRLF; compare canonical LF source bytes.
        s = normalize_old_bytes(b)
        assert hashlib.sha256(s.encode()).hexdigest()==sha, name
        originals[name]=s
        new = (ROOT / name).read_text()
        new = re.sub(r"^module\n\n", "", new)
        new = new.replace("public import ", "import ").replace("\n@[expose] public section\n", "")
        new = new.replace("Mathlib.Basic.Real.Basic","Mathlib.Data.Real.Basic")
        new = new.replace("Mathlib.Analysis.Real.Sqrt","Mathlib.Data.Real.Sqrt")
        if name=="ReleaseThree.lean":
            for a,b in [("ite_true","if_true"),("ite_eq_left","if_pos"),("ite_eq_right","if_neg")]:
                new=re.sub(r"\b"+a+r"\b",b,new)
            new = new.replace("  have : Nontrivial ι :=", "  haveI : Nontrivial ι :=")
            old = "  rw [← mul_sum] at this\n  unfold pairing\n  convert this using 1"
            assert new.count(old)==1
            new=new.replace(old,"  rw [← mul_sum] at this\n  convert this using 1")
        assert new==s, "unexpected change outside reviewed port edits: "+name
    challenge=(ROOT/"Challenge.lean").read_text()
    pieces=[
       re.search(r"noncomputable def edgeSum[\s\S]+?(?=\n\ntheorem edgeSum_insert)", originals["PairRestriction.lean"]).group(0),
       re.search(r"def IsSwitchedTriangle[\s\S]+?(?=\n\nprivate theorem signed_edge)", originals["ReleaseThree.lean"]).group(0),
       re.search(r"(?m)^def Q [\s\S]+?(?=\n\ndef V )", originals["CubeInduction.lean"]).group(0),
       re.search(r"(?m)^def V [^\n]+", originals["CubeInduction.lean"]).group(0),
       re.search(r"(?m)^def Valid [\s\S]+?(?=\n\nomit \[DecidableEq)", originals["CubeInduction.lean"]).group(0),
    ]
    assert all(piece in challenge for piece in pieces)
    for new_name, old_name in zip(STATEMENTS,("nonnegative_cube_energy_le_three", "nonnegative_cube_equality")):
        a=theorem_surface(challenge,new_name).replace(new_name,old_name)
        b=theorem_surface(originals["CubeInduction.lean"],old_name)
        assert a==b, old_name
    print("PASS all five Challenge definition bodies and both full theorem types match frozen source")
    print("PASS all original proof bodies identical modulo explicitly listed module/API/tactic migration edits")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--original", type=Path)
    args=parser.parse_args()
    check_shape()
    if args.original:
        check_fidelity(args.original)
