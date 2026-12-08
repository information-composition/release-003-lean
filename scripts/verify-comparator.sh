#!/usr/bin/env bash
# Mirrors the official PalomarTemplate's bundled-kernel setup, with the
# necessary Mathlib cache narrowed to the imports of this five-file project.
# No sandbox options or host security settings are overridden.
set -euo pipefail
cd "$(dirname "$0")/.."
for tool in lake lean python3 bwrap; do
  command -v "$tool" >/dev/null
done
prefix=$(lean --print-prefix)
lean --version
for tool in leanexport leanchecker nanoda_bin con-ron; do
  test -x "$prefix/bin/$tool"
done
lake exe cache get Mathlib.Algebra.Order.BigOperators.Ring.Finset Mathlib.Algebra.BigOperators.Ring.Finset Mathlib.Basic.Real.Basic Mathlib.Data.Fintype.BigOperators Mathlib.Data.Fintype.EquivFin Mathlib.Tactic.Linarith Mathlib.Tactic.Ring Mathlib.Tactic.Positivity Mathlib.Tactic.FieldSimp Mathlib.Analysis.Real.Sqrt
lake build
config=$(mktemp "${TMPDIR:-/tmp}/release003-comparator.XXXXXX")
trap 'rm -f "$config"' EXIT
python3 - comparator.json "$config" "$prefix" <<'PY'
import json
import pathlib
import sys

source, destination, prefix = sys.argv[1:]
config = json.loads(pathlib.Path(source).read_text(encoding="utf-8"))
assert "external_kernels" not in config
assert "enable_nanoda" not in config
config["external_kernels"] = {
    "nanoda": [f"{prefix}/bin/nanoda_bin"],
    "con-ron": [f"{prefix}/bin/con-ron"],
}
pathlib.Path(destination).write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
PY
lake comparator --config "$config" --paranoid
