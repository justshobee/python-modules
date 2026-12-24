#!/usr/bin/env bash
# Tester for py02 - Garden Guardian
# Usage: bash test_py02.sh [path_to_repo]   (default: current directory)

ROOT="${1:-.}"
export PYTHONDONTWRITEBYTECODE=1
PASS=0
FAIL=0

ok() { printf '  \033[32m[OK]\033[0m %s\n' "$1"; PASS=$((PASS + 1)); }
ko() {
    printf '  \033[31m[KO]\033[0m %s\n' "$1"
    [ -n "$2" ] && printf '%s\n' "$2" | sed 's/^/       /'
    FAIL=$((FAIL + 1))
}

# check_output <text expected in the program output>
check_output() {
    if grep -qF -- "$1" <<< "$OUT"; then ok "output has: $1"
    else ko "output missing: $1"; fi
}

# unit <label> <python code>  (the exercise module is imported as m)
unit() {
    local res
    if res=$(cd "$DIR" && timeout 5 python3 -c "
import $MOD as m

def raises(exc, func, *args):
    try:
        func(*args)
    except exc:
        return True
    return False

$2" 2>&1); then ok "$1"
    else ko "$1" "$(tail -n 3 <<< "$res")"; fi
}

# setup <exercise dir> <module name>
setup() {
    DIR="$ROOT/$1"
    MOD="$2"
    printf '\n=== %s/%s.py ===\n' "$1" "$MOD"
    if [ ! -f "$DIR/$MOD.py" ]; then ko "file not found"; return 1; fi

    local res
    if command -v flake8 > /dev/null; then
        if res=$(flake8 "$DIR/$MOD.py" 2>&1); then ok "flake8"
        else ko "flake8" "$res"; fi
    else ko "flake8 is not installed"; fi

    if command -v mypy > /dev/null; then
        res=$(cd "$DIR" && mypy --disallow-untyped-defs \
            --disallow-incomplete-defs --cache-dir=/dev/null "$MOD.py" 2>&1)
        local status=$?
        # ex2 must keep its intentional TypeError
        if [ "$MOD" = "ft_different_errors" ] && [ "$status" -eq 1 ] &&
            ! grep ': error:' <<< "$res" | grep -qv 'Unsupported operand'; then
            ok "mypy (only the expected TypeError)"
        elif [ "$status" -eq 0 ]; then ok "mypy"
        else ko "mypy" "$res"; fi
    else ko "mypy is not installed"; fi

    OUT=$(cd "$DIR" && timeout 5 python3 "$MOD.py" 2>&1)
    local status=$?
    if [ "$status" -eq 0 ] && ! grep -q '^Traceback' <<< "$OUT"; then
        ok "runs without crashing"
    else ko "program crashed (exit $status)" "$(tail -n 4 <<< "$OUT")"; fi
}

if setup ex0 ft_first_exception; then
    check_output "Temperature is now 25°C"
    check_output "Caught input_temperature error: invalid literal"
    unit "'25' returns int 25" "assert m.input_temperature('25') == 25"
    unit "'abc' raises" "assert raises(Exception, m.input_temperature, 'abc')"
fi

if setup ex1 ft_raise_exception; then
    check_output "Temperature is now 25°C"
    check_output "100°C is too hot"
    check_output "-50°C is too cold"
    unit "limits 0 and 40 are accepted" \
        "assert m.input_temperature('0') == 0 and m.input_temperature('40') == 40"
    # unit "41 raises" "assert raises(Exception, m.input_temperature, '41')"
    # unit "-1 raises" "assert raises(Exception, m.input_temperature, '-1')"
fi

if setup ex2 ft_different_errors; then
    for name in ValueError ZeroDivisionError FileNotFoundError TypeError; do
        check_output "Caught $name"
    done
    check_output "Operation completed successfully"
    unit "operation 0 raises ValueError" \
        "assert raises(ValueError, m.garden_operations, 0)"
    unit "operation 1 raises ZeroDivisionError" \
        "assert raises(ZeroDivisionError, m.garden_operations, 1)"
    unit "operation 2 raises FileNotFoundError" \
        "assert raises(FileNotFoundError, m.garden_operations, 2)"
    unit "operation 3 raises TypeError" \
        "assert raises(TypeError, m.garden_operations, 3)"
    unit "other operations just return" \
        "m.garden_operations(4); m.garden_operations(42)"
fi

if setup ex3 ft_custom_errors; then
    check_output "Caught PlantError"
    check_output "Caught WaterError"
    check_output "Caught GardenError"
    unit "inheritance is correct" "
assert issubclass(m.GardenError, Exception)
assert issubclass(m.PlantError, m.GardenError)
assert issubclass(m.WaterError, m.GardenError)"
    unit "each error has a default message" "
for cls in (m.GardenError, m.PlantError, m.WaterError):
    assert str(cls()), cls.__name__"
    unit "custom message is kept" "assert str(m.PlantError('hi')) == 'hi'"
fi

if setup ex4 ft_finally_block; then
    check_output "Opening watering system"
    check_output "Closing watering system"
    check_output "Caught PlantError"
    opened=$(grep -c "Opening watering system" <<< "$OUT")
    closed=$(grep -c "Closing watering system" <<< "$OUT")
    if [ "$opened" -gt 0 ] && [ "$opened" -eq "$closed" ]; then
        ok "every opening has a closing"
    else ko "opened $opened time(s), closed $closed time(s)"; fi
    unit "'Tomato' is watered" "m.water_plant('Tomato')"
    unit "'lettuce' raises PlantError" \
        "assert raises(m.PlantError, m.water_plant, 'lettuce')"
fi

printf '\nPassed: %d   Failed: %d\n' "$PASS" "$FAIL"
[ "$FAIL" -eq 0 ]
