#!/bin/bash
# run before every release: random battles, sieges by hand orders, way-finding, old saves
cd "$(dirname "$0")"
timeout 330 python3 hunt.py ${1:-$RANDOM} ${2:-240} | grep -v "no end after"   # want: no lines but battles / log {} / page []
timeout 220 python3 stand2.py | cut -c1-60                                      # want: every city True, no indented lines
timeout 90 python3 ts.py                                                        # want: same True twice, ERR []
