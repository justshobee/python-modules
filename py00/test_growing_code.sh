#!/usr/bin/env bash
# ============================================================================
#  test_growing_code.sh - tester for the "Growing Code" Python module (ex0-ex7)
# ============================================================================
#  What it checks, for every exercise:
#    1. the file exists with the exact requested name
#    2. structure: only functions at module level (no __main__ block, no direct
#       call), and a warning for calls outside the "Authorized" list
#    3. flake8 (if installed)
#    4. behaviour: runs your function with piped stdin and compares stdout
#    5. ex6: the recursive version really recurses
#    6. ex7: exact signature, mypy (if installed), returns None
#
#  Usage:
#    ./test_growing_code.sh                 # everything, from the project root
#    ./test_growing_code.sh ex2 ex7         # only some exercises
#    ./test_growing_code.sh -d ~/python_01  # project root somewhere else
#    ./test_growing_code.sh -q              # quiet: only failures + summary
#
#  Expected layout (a flat layout with all files in the root also works):
#    ex0/ft_hello_garden.py            ex4/ft_plant_age.py
#    ex1/ft_garden_name.py             ex5/ft_water_reminder.py
#    ex2/ft_plot_area.py               ex6/ft_count_harvest_iterative.py
#    ex3/ft_harvest_total.py           ex6/ft_count_harvest_recursive.py
#                                      ex7/ft_seed_inventory.py
#
#  NOTE: stdin is piped, so the answers you "type" are NOT echoed. The prompt
#  is therefore directly followed by the next output. For example ex1 gives:
#      Enter garden name: Garden: Community Garden
#      Status: Growing well!
#  while in a real terminal you also see what you typed. That is normal.
# ============================================================================

set -u

ROOT="."
QUIET=0
SELECTED=()

usage() {
    sed -n '2,/^# =\{20,\}$/p' "$0" | sed -n '/Usage:/,/^#$/p' | sed 's/^# \{0,2\}//'
}

while (($#)); do
    case "$1" in
        -d) ROOT="${2:?missing directory after -d}"; shift 2 ;;
        -q) QUIET=1; shift ;;
        -h | --help) usage; exit 0 ;;
        ex[0-7]) SELECTED+=("$1"); shift ;;
        *) echo "unknown argument: $1" >&2; usage; exit 2 ;;
    esac
done

# ---------------------------------------------------------------- colours ---
if [[ -t 1 ]]; then
    GRN=$'\033[32m'; RED=$'\033[31m'; YEL=$'\033[33m'
    CYN=$'\033[36m'; BLD=$'\033[1m'; RST=$'\033[0m'
else
    GRN=''; RED=''; YEL=''; CYN=''; BLD=''; RST=''
fi

PASS=0; FAIL=0; WARN=0
CUR_DIR="."; CUR_FILE=""; EXPECTED=""; LAST_ERR=""

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

pass() { PASS=$((PASS + 1)); ((QUIET)) || printf '  %s✔%s %s\n' "$GRN" "$RST" "$1"; return 0; }
fail() { FAIL=$((FAIL + 1)); printf '  %s✘%s %s\n' "$RED" "$RST" "$1"; return 0; }
warn() { WARN=$((WARN + 1)); printf '  %s!%s %s\n' "$YEL" "$RST" "$1"; return 0; }
section() { printf '\n%s== %s ==%s\n' "$BLD" "$1" "$RST"; }

want() {
    ((${#SELECTED[@]} == 0)) && return 0
    local e
    for e in "${SELECTED[@]}"; do [[ $e == "$1" ]] && return 0; done
    return 1
}

# ------------------------------------------------------------ environment ---
if ! command -v python3 >/dev/null 2>&1; then
    echo "python3 not found" >&2; exit 2
fi
if ! python3 -c 'import sys; sys.exit(sys.version_info < (3, 10))'; then
    printf '%s! Python 3.10+ is required by the subject (you have %s)%s\n' \
        "$YEL" "$(python3 -V 2>&1)" "$RST"
fi

if command -v flake8 >/dev/null 2>&1; then FLAKE8=(flake8)
elif python3 -m flake8 --version >/dev/null 2>&1; then FLAKE8=(python3 -m flake8)
else FLAKE8=(); fi

if python3 -m mypy --version >/dev/null 2>&1; then MYPY=(python3 -m mypy)
elif command -v mypy >/dev/null 2>&1; then MYPY=(mypy)
else MYPY=(); fi

# ------------------------------------------------- AST structure checker ----
cat > "$TMP/ast_check.py" <<'PY'
import ast
import sys

path = sys.argv[1]
allowed = set(filter(None, sys.argv[2].split(",")))
methods_ok = sys.argv[3] == "1"
mode = sys.argv[4] if len(sys.argv) > 4 else ""

with open(path, encoding="utf-8") as fh:
    src = fh.read()
try:
    tree = ast.parse(src)
except SyntaxError as e:
    print(f"FAIL syntax error line {e.lineno}: {e.msg}")
    sys.exit(0)

# 1) only functions at module level
for node in tree.body:
    if isinstance(node, ast.FunctionDef):
        continue
    if isinstance(node, (ast.Import, ast.ImportFrom)):
        print(f"WARN line {node.lineno}: import statement "
              "(not in the authorized list)")
        continue
    if (isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, str)):
        continue  # docstring
    if isinstance(node, ast.If) and "__name__" in ast.unparse(node.test):
        print(f"FAIL line {node.lineno}: 'if __name__ == ...' block "
              "is forbidden")
    else:
        print(f"FAIL line {node.lineno}: code outside a function "
              f"({type(node).__name__})")

# 2) calls outside the authorized list
defined = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
seen = set()
for node in ast.walk(tree):
    if not isinstance(node, ast.Call):
        continue
    f = node.func
    if isinstance(f, ast.Name):
        if f.id not in allowed and f.id not in defined and f.id not in seen:
            seen.add(f.id)
            print(f"WARN line {node.lineno}: {f.id}() is not in the "
                  "authorized list")
    elif isinstance(f, ast.Attribute) and not methods_ok:
        if f.attr not in seen:
            seen.add(f.attr)
            print(f"WARN line {node.lineno}: method .{f.attr}() is not in "
                  "the authorized list")

# 3) recursion check
if mode == "recursive":
    recursive = False
    for fn in ast.walk(tree):
        if not isinstance(fn, ast.FunctionDef):
            continue
        for c in ast.walk(fn):
            if (isinstance(c, ast.Call) and isinstance(c.func, ast.Name)
                    and c.func.id == fn.name):
                recursive = True
    if not recursive:
        print("FAIL no function calls itself: this is not recursive")
    for n in ast.walk(tree):
        if isinstance(n, (ast.For, ast.While)):
            print(f"WARN line {n.lineno}: loop found in the recursive version")
PY

# ---------------------------------------------------------------- helpers ---
locate() { # locate <exN> <file.py>  -> prints the path, or fails
    local f
    for f in "$ROOT/$1/$2" "$ROOT/$2"; do
        if [[ -f $f ]]; then printf '%s' "$f"; return 0; fi
    done
    return 1
}

static_checks() { # static_checks <path> <allowed calls> <methods_ok 0|1> [recursive]
    local line issues=0
    while IFS= read -r line; do
        case "$line" in
            FAIL*) fail "${line#FAIL }"; issues=1 ;;
            WARN*) warn "${line#WARN }"; issues=1 ;;
        esac
    done < <(python3 "$TMP/ast_check.py" "$1" "$2" "$3" "${4:-}")
    ((issues)) || pass "structure OK (only functions, authorized calls only)"
}

lint_check() { # lint_check <path>
    local out
    ((${#FLAKE8[@]})) || return 0
    if out=$("${FLAKE8[@]}" "$1" 2>&1); then
        pass "flake8"
    else
        fail "flake8"
        printf '%s\n' "$out" | sed 's/^/        /'
    fi
}

check_file() { # check_file <exN> <file.py> <allowed calls> <methods_ok> [recursive]
    local f
    if ! f=$(locate "$1" "$2"); then
        fail "$2 not found (expected in $ROOT/$1/)"
        return 1
    fi
    pass "$2 found"
    CUR_FILE=$f
    CUR_DIR=$(dirname "$f")
    LAST_ERR=""
    static_checks "$f" "$3" "$4" "${5:-}"
    lint_check "$f"
    return 0
}

show_dump() { # show_dump <title> <file>
    printf '        %s%s%s\n' "$CYN" "$1" "$RST"
    if [[ -s $2 ]]; then
        cat -A "$2" | sed 's/^/          | /'
    else
        printf '          | (nothing)\n'
    fi
}

# run_case <label> <module> <function> <stdin (printf %b)> <expected stdout> [python call args]
run_case() {
    local label=$1 mod=$2 func=$3 stdin=$4 expected=$5 args=${6:-}
    local out="$TMP/out" err="$TMP/err" exp="$TMP/exp" rc
    printf '%s' "$expected" > "$exp"
    printf '%b' "$stdin" | timeout 5 python3 -c "
import sys
sys.path.insert(0, sys.argv[1])
from $mod import $func
$func($args)
" "$CUR_DIR" > "$out" 2> "$err"
    rc=$?
    if ((rc == 124)); then
        fail "$label - timeout (infinite loop?)"
    elif ((rc != 0)); then
        fail "$label - crashed (exit code $rc)"
        tail -n 6 "$err" > "$TMP/tail"
        if [[ $(<"$TMP/tail") == "$LAST_ERR" ]]; then
            printf '        (same error as above)\n'
        else
            LAST_ERR=$(<"$TMP/tail")
            sed 's/^/        /' "$TMP/tail"
        fi
    elif cmp -s "$exp" "$out"; then
        pass "$label"
    else
        fail "$label"
        show_dump "expected (\$ = end of line):" "$exp"
        show_dump "got:" "$out"
    fi
}

harvest_expected() { # harvest_expected <n>  -> sets EXPECTED
    local n=$1 i
    EXPECTED="Days until harvest: "
    for ((i = 1; i <= n; i++)); do EXPECTED+="Day $i"$'\n'; done
    EXPECTED+=$'Harvest time!\n'
}

# ======================================================================= ex0
if want ex0; then
    section "Exercise 0 - ft_hello_garden"
    if check_file ex0 ft_hello_garden.py "print" 0; then
        run_case "prints the welcome message" ft_hello_garden ft_hello_garden \
            "" $'Hello, Garden Community!\n'
    fi
fi

# ======================================================================= ex1
if want ex1; then
    section "Exercise 1 - ft_garden_name"
    if check_file ex1 ft_garden_name.py "input,print" 0; then
        run_case "Community Garden" ft_garden_name ft_garden_name \
            "Community Garden\n" \
            $'Enter garden name: Garden: Community Garden\nStatus: Growing well!\n'
        run_case "another name (no hardcoding)" ft_garden_name ft_garden_name \
            "Sunny Roots\n" \
            $'Enter garden name: Garden: Sunny Roots\nStatus: Growing well!\n'
        run_case "single word" ft_garden_name ft_garden_name \
            "Eden\n" \
            $'Enter garden name: Garden: Eden\nStatus: Growing well!\n'
    fi
fi

# ======================================================================= ex2
if want ex2; then
    section "Exercise 2 - ft_plot_area"
    if check_file ex2 ft_plot_area.py "input,int,print" 0; then
        run_case "5 x 3 = 15" ft_plot_area ft_plot_area "5\n3\n" \
            $'Enter length: Enter width: Plot area: 15\n'
        run_case "12 x 12 = 144" ft_plot_area ft_plot_area "12\n12\n" \
            $'Enter length: Enter width: Plot area: 144\n'
        run_case "1 x 1 = 1" ft_plot_area ft_plot_area "1\n1\n" \
            $'Enter length: Enter width: Plot area: 1\n'
        run_case "0 x 9 = 0" ft_plot_area ft_plot_area "0\n9\n" \
            $'Enter length: Enter width: Plot area: 0\n'
        run_case "length and width are not swapped (7 x 2)" ft_plot_area ft_plot_area "7\n2\n" \
            $'Enter length: Enter width: Plot area: 14\n'
    fi
fi

# ======================================================================= ex3
if want ex3; then
    section "Exercise 3 - ft_harvest_total"
    if check_file ex3 ft_harvest_total.py "input,int,print" 0; then
        run_case "5 + 8 + 3 = 16" ft_harvest_total ft_harvest_total "5\n8\n3\n" \
            $'Day 1 harvest: Day 2 harvest: Day 3 harvest: Total harvest: 16\n'
        run_case "10 + 20 + 30 = 60" ft_harvest_total ft_harvest_total "10\n20\n30\n" \
            $'Day 1 harvest: Day 2 harvest: Day 3 harvest: Total harvest: 60\n'
        run_case "0 + 0 + 0 = 0" ft_harvest_total ft_harvest_total "0\n0\n0\n" \
            $'Day 1 harvest: Day 2 harvest: Day 3 harvest: Total harvest: 0\n'
        run_case "12 + 7 + 100 = 119" ft_harvest_total ft_harvest_total "12\n7\n100\n" \
            $'Day 1 harvest: Day 2 harvest: Day 3 harvest: Total harvest: 119\n'
    fi
fi

# ======================================================================= ex4
if want ex4; then
    section "Exercise 4 - ft_plant_age"
    if check_file ex4 ft_plant_age.py "input,int,print" 0; then
        P=$'Enter plant age in days: '
        READY=$'Plant is ready to harvest!\n'
        WAIT=$'Plant needs more time to grow.\n'
        run_case "75 -> ready" ft_plant_age ft_plant_age "75\n" "$P$READY"
        run_case "45 -> needs more time" ft_plant_age ft_plant_age "45\n" "$P$WAIT"
        run_case "61 -> ready (just above 60)" ft_plant_age ft_plant_age "61\n" "$P$READY"
        run_case "60 -> needs more time (strictly more than 60)" ft_plant_age ft_plant_age "60\n" "$P$WAIT"
        run_case "59 -> needs more time" ft_plant_age ft_plant_age "59\n" "$P$WAIT"
        run_case "0 -> needs more time" ft_plant_age ft_plant_age "0\n" "$P$WAIT"
        run_case "365 -> ready" ft_plant_age ft_plant_age "365\n" "$P$READY"
    fi
fi

# ======================================================================= ex5
if want ex5; then
    section "Exercise 5 - ft_water_reminder"
    if check_file ex5 ft_water_reminder.py "input,int,print" 0; then
        P=$'Days since last watering: '
        WATER=$'Water the plants!\n'
        FINE=$'Plants are fine\n'
        run_case "4 -> water" ft_water_reminder ft_water_reminder "4\n" "$P$WATER"
        run_case "1 -> fine" ft_water_reminder ft_water_reminder "1\n" "$P$FINE"
        run_case "3 -> water (just above 2)" ft_water_reminder ft_water_reminder "3\n" "$P$WATER"
        run_case "2 -> fine (strictly more than 2)" ft_water_reminder ft_water_reminder "2\n" "$P$FINE"
        run_case "0 -> fine" ft_water_reminder ft_water_reminder "0\n" "$P$FINE"
        run_case "30 -> water" ft_water_reminder ft_water_reminder "30\n" "$P$WATER"
    fi
fi

# ======================================================================= ex6
if want ex6; then
    section "Exercise 6 - ft_count_harvest_iterative"
    if check_file ex6 ft_count_harvest_iterative.py "input,int,print,range" 0; then
        for n in 5 1 10 25; do
            harvest_expected "$n"
            run_case "count to $n" ft_count_harvest_iterative \
                ft_count_harvest_iterative "$n\n" "$EXPECTED"
        done
    fi

    section "Exercise 6 - ft_count_harvest_recursive"
    if check_file ex6 ft_count_harvest_recursive.py "input,int,print,range" 0 recursive; then
        for n in 5 1 10 25; do
            harvest_expected "$n"
            run_case "count to $n" ft_count_harvest_recursive \
                ft_count_harvest_recursive "$n\n" "$EXPECTED"
        done
    fi
fi

# ======================================================================= ex7
if want ex7; then
    section "Exercise 7 - ft_seed_inventory"
    if check_file ex7 ft_seed_inventory.py "print" 1; then
        SIG='def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:'
        if grep -qF "$SIG" "$CUR_FILE"; then
            pass "exact signature"
        else
            fail "signature must be exactly: $SIG"
        fi

        if ((${#MYPY[@]})); then
            if out=$(cd "$CUR_DIR" && "${MYPY[@]}" --strict "$(basename "$CUR_FILE")" 2>&1); then
                pass "mypy --strict"
            else
                fail "mypy --strict"
                printf '%s\n' "$out" | sed 's/^/        /'
            fi
        fi

        run_case "tomato / packets" ft_seed_inventory ft_seed_inventory "" \
            $'Tomato seeds: 15 packets available\n' '"tomato", 15, "packets"'
        run_case "carrot / grams" ft_seed_inventory ft_seed_inventory "" \
            $'Carrot seeds: 8 grams total\n' '"carrot", 8, "grams"'
        run_case "lettuce / area" ft_seed_inventory ft_seed_inventory "" \
            $'Lettuce seeds: covers 12 square meters\n' '"lettuce", 12, "area"'
        run_case "other seed + packets" ft_seed_inventory ft_seed_inventory "" \
            $'Pepper seeds: 0 packets available\n' '"pepper", 0, "packets"'
        run_case "other seed + area" ft_seed_inventory ft_seed_inventory "" \
            $'Radish seeds: covers 100 square meters\n' '"radish", 100, "area"'
        run_case "unknown unit -> only 'Unknown unit type'" ft_seed_inventory ft_seed_inventory "" \
            $'Unknown unit type\n' '"basil", 3, "kg"'
        run_case "empty unit -> only 'Unknown unit type'" ft_seed_inventory ft_seed_inventory "" \
            $'Unknown unit type\n' '"basil", 3, ""'

        ret=$(cd "$CUR_DIR" && python3 -c '
import contextlib
import io
from ft_seed_inventory import ft_seed_inventory as f
with contextlib.redirect_stdout(io.StringIO()):
    r = f("tomato", 1, "packets")
print(r is None)' 2>&1)
        if [[ $ret == True ]]; then
            pass "returns None (prints, does not return)"
        else
            fail "must return None (got: $ret)"
        fi
    fi
fi

# ===================================================================== summary
printf '\n%s== Summary ==%s\n' "$BLD" "$RST"
printf '  %spassed: %d%s   %sfailed: %d%s   %swarnings: %d%s\n' \
    "$GRN" "$PASS" "$RST" "$RED" "$FAIL" "$RST" "$YEL" "$WARN" "$RST"
if ((${#FLAKE8[@]} == 0)); then
    printf '  %sflake8 not found - not checked (pip install --user flake8)%s\n' "$YEL" "$RST"
fi
if ((${#MYPY[@]} == 0)) && want ex7; then
    printf '  %smypy not found - ex7 typing not checked (pip install --user mypy)%s\n' "$YEL" "$RST"
fi

((FAIL == 0))
