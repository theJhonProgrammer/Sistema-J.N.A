#!/bin/bash
set -e; cd "$(dirname "$0")"
python3 verifica_formulas.py
iverilog -o tb_bcd.vvp bcd_binario.v tb_bcd.v && vvp tb_bcd.vvp
for top in wrap3_A wrap3_B wrap3_C wrap3_D wrap3_E wrap4_A wrap4_B wrap4_C wrap4_D wrap4_E; do
  echo "== $top =="
  yosys -p "read_verilog bcd_binario.v wrappers.v; synth_ice40 -top $top -json $top.json; stat; ltp" 2>&1 | grep -E 'SB_LUT4|SB_CARRY|Longest|Estimated'
  nextpnr-ice40 --hx8k --package ct256 --json $top.json --asc $top.asc --freq 200 --seed 1 2>&1 | grep -E 'Max frequency|Critical path' || true
  icetime -d hx8k -C chipdb-8k.txt -t $top.asc 2>&1 | tail -3 || true
done
yosys -V; nextpnr-ice40 --version; icetime --version || true
