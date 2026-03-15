#!/bin/bash
set -e

# set color variables
RED="\033[31m"
GREEN="\033[32m"
YELLOW="\033[33m"
BLUE="\033[34m"
MAGENTA="\033[35m"
CYAN="\033[36m"
WHITE="\033[37m"
RESET="\033[0m"

echo -e "${BLUE}[RUN] Running BPE implementation${RESET}"

echo -e "${BLUE}[RUN] Activating virtual environment${RESET}"
source venv/bin/activate
echo -e "${GREEN}[RUN] Virtual environment activated${RESET}"
echo "[RUN] Current virtual environment: $(which python3)"
echo -e "${BLUE}[RUN] Current python version: $(python3 --version)${RESET}"
echo -e "${BLUE}[RUN] Current python path: $(which python3)${RESET}"
echo -e "${BLUE}[RUN] Current python executable: $(which python3)${RESET}"

echo -e "${GREEN}[RUN] Current path: $(pwd)${RESET}"

echo -e "${BLUE}[RUN] Running BPE implementation${RESET}"
python3 template.py
echo -e "${GREEN}[RUN] BPE implementation finished${RESET}"

echo -e "${BLUE}[RUN] Comparing outputs (ignoring whitespace)${RESET}"
PASS=0
FAIL=0
for pair in "myoutput.txt:output.txt" "myoutput1.txt:output1.txt" "myoutput2.txt:output2.txt"; do
    MY=$(echo "$pair" | cut -d: -f1)
    REF=$(echo "$pair" | cut -d: -f2)
    if [ ! -f "$MY" ]; then
        echo -e "${RED}FAIL: $MY not found${RESET}"
        FAIL=$((FAIL + 1))
        continue
    fi

    echo -e "${BLUE}[RUN] Comparing $MY and $REF${RESET}"
    # Compare ignoring all whitespace
    diff "$MY" "$REF"
done

echo -e "${BLUE}[RUN] Results: $PASS passed, $FAIL failed${RESET}"

if [ $FAIL -eq 0 ]; then
    echo -e "${GREEN}[RUN] All tests passed!${RESET}"
    exit 0
else
    echo -e "${RED}[RUN] Some tests failed!${RESET}"
    exit 1
fi
