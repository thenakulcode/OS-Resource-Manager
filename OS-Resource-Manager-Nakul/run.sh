#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
if [[ "$1" == "--test" ]]; then python3 -m unittest discover -s tests -v
elif [[ "$1" == "--demo" ]]; then python3 main.py --demo
else python3 main.py
fi
