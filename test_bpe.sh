#!/bin/bash
set -e

echo "=== Running BPE implementation ==="
python3 template.py

echo ""
echo "=== Comparing outputs (ignoring whitespace) ==="

PASS=0
FAIL=0

for pair in "myoutput.txt:output.txt" "myoutput1.txt:output1.txt" "myoutput2.txt:output2.txt"; do
    MY=$(echo "$pair" | cut -d: -f1)
    REF=$(echo "$pair" | cut -d: -f2)

    if [ ! -f "$MY" ]; then
        echo "FAIL: $MY not found"
        FAIL=$((FAIL + 1))
        continue
    fi

    # Compare ignoring all whitespace
    MY_CLEAN=$(tr -d '[:space:]' < "$MY")
    REF_CLEAN=$(tr -d '[:space:]' < "$REF")

    if [ "$MY_CLEAN" = "$REF_CLEAN" ]; then
        echo "PASS: $MY matches $REF"
        PASS=$((PASS + 1))
    else
        echo "FAIL: $MY differs from $REF"
        FAIL=$((FAIL + 1))
        # Show first difference area
        diff <(fold -w 80 <<< "$MY_CLEAN") <(fold -w 80 <<< "$REF_CLEAN") | head -30
        echo "..."
    fi
done

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="

if [ $FAIL -eq 0 ]; then
    echo "All tests passed!"
    exit 0
else
    exit 1
fi
