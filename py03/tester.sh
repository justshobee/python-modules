#!/bin/bash
# Run from your py03 folder: bash tester.sh
G='\033[32m'; R='\033[31m'; N='\033[0m'
pass=0; fail=0

ok() { echo -e "  ${G}OK${N} $1"; pass=$((pass + 1)); }
ko() { echo -e "  ${R}KO${N} $1"; fail=$((fail + 1)); }

# go <stdin> <file> [args...] : saves output in $out and exit code in $code
go() {
    local input="$1"; shift
    out=$(printf '%b' "$input" | timeout 5 python3 "$@" 2>&1 | head -3000
          exit "${PIPESTATUS[1]}")
    code=$?
}
has() { if grep -qE -- "$2" <<< "$out"; then ok "$1"; else ko "$1"; fi; }
alive() {
    if grep -q "can.t open file" <<< "$out"; then ko "$1: file missing"; return; fi
    if [ $code -eq 124 ] || [ $code -eq 141 ]; then ko "$1: hangs / loops"
    elif grep -q Traceback <<< "$out"; then ko "$1: traceback"
    else ok "$1: no crash"; fi
}

echo "== ex0 =="
f=ex0/ft_command_quest.py
go "" $f; alive "no args"
has "says no arguments" "No arguments provided!"
has "total is 1" "Total arguments: 1$"
go "" $f hello world 42
has "3 received" "Arguments received: 3"
has "argument 3" "Argument 3: 42"
has "total is 4" "Total arguments: 4$"
go "" $f "Data Quest"
has "quoted arg stays whole" "Argument 1: Data Quest"

echo "== ex1 =="
f=ex1/ft_score_analytics.py
go "" $f 1500 2300 1800 2100 1950; alive "normal"
has "list" "\[1500, 2300, 1800, 2100, 1950\]"
has "players" "Total players *: *5$"
has "total" "Total score *: *9650$"
has "average" "Average score *: *1930.0$"
has "high" "High score *: *2300$"
has "low" "Low score *: *1500$"
has "range" "Score range *: *800$"
go "" $f; alive "no args"
has "usage message" "No scores provided\. +Usage"
go "" $f ab ac; alive "only invalid"
has "reports ab" "Invalid parameter: 'ab'"
has "reports ac" "Invalid parameter: 'ac'"
go "" $f 5 ab 9; alive "mixed"
has "keeps valid values" "\[5, 9\]"

go "" $f 100 250 180 90 300; alive "correction test"
has "total 920" "Total score *: *920$"
has "average 184" "Average score *: *184.0$"
has "range 210" "Score range *: *210$"
go "" $f 100 abc 200; alive "correction invalid input"
has "total 300" "Total score *: *300$"
has "average 150" "Average score *: *150.0$"

echo "== ex2 =="
f=ex2/ft_coordinate_system.py
go "hello world\n1.0 , 2.5, 3.0\n4,abc,5\n4,5,6\n" $f; alive "normal"
has "first set title" "Get a first set of coordinates"
has "invalid syntax" "Invalid syntax"
has "tuple" "\(1\.0, 2\.5, 3\.0\)"
has "distance to center" "Distance to center: 4\.0311"
has "names bad value" "Error on parameter 'abc'"
has "second distance" "Distance between the 2 sets of coordinates: 4\.9244"
go "1,2\n1,2,3,4\n1,2,3\n4,5,6\n" $f; alive "wrong number of values"
go "" $f; alive "Ctrl+D at start"
go "1,2,3\n" $f; alive "Ctrl+D on second set"
out=$(sleep 3 | timeout -s INT 1 python3 $f 2>&1); code=0; alive "Ctrl+C"

echo "== ex3 (20 random runs) =="
if python3 - << 'PY'
import ast, re, subprocess, sys
TOTAL = 30  # size of your achievements list
for _ in range(20):
    r = subprocess.run(
        [sys.executable, "ex3/ft_achievement_tracker.py"],
        capture_output=True, text=True, timeout=5)
    players, only, miss, distinct, common = {}, {}, {}, None, None
    for line in r.stdout.splitlines():
        if m := re.match(r"Player (\w+): (.*)", line):
            players[m[1]] = ast.literal_eval(m[2])
        elif m := re.match(r"All distinct achievements: (.*)", line):
            distinct = ast.literal_eval(m[1])
        elif m := re.match(r"Common achievements: (.*)", line):
            common = ast.literal_eval(m[1])
        elif m := re.match(r"Only (\w+) has: (.*)", line):
            only[m[1]] = ast.literal_eval(m[2])
        elif m := re.match(r"(\w+) is missing:? (.*)", line):
            miss[m[1]] = ast.literal_eval(m[2])
    errors = []
    if len(players) < 4:
        errors.append("need at least 4 players")
    else:
        if distinct != set().union(*players.values()):
            errors.append("wrong distinct set")
        if common != set.intersection(*players.values()):
            errors.append("wrong common set")
        for name, own in players.items():
            others = set().union(
                *(s for n, s in players.items() if n != name))
            if only.get(name) != own - others:
                errors.append(f"wrong 'only' for {name}")
            gone = miss.get(name)
            if gone is None or gone & own or len(gone | own) != TOTAL:
                errors.append(f"wrong 'missing' for {name}")
    if errors or r.returncode:
        print("    " + "\n    ".join(errors or [r.stderr[-300:]]))
        sys.exit(1)
PY
then ok "sets are correct"; else ko "sets are wrong"; fi

echo "== ex4 =="
f=ex4/ft_inventory_system.py
go "" $f sword:1 potion:5 shield:2 armor:3 helmet:1 sword:2 hello key:value
alive "subject example"
has "redundant" "Redundant item 'sword'"
has "bad syntax" "invalid parameter 'hello'"
has "bad quantity" "Quantity error for 'key'"
has "total" "Total quantity of the 5 items: 12$"
has "percentage" "potion represents 41\.7%"
has "most" "most abundant: potion with quantity 5"
has "least (tie: first)" "least abundant: sword with quantity 1"
has "new item added" "Updated inventory: .*sword.*, '"
go "" $f sword:9 potion:10
has "10 is more than 9" "most abundant: potion"
has "9 is less than 10" "least abundant: sword"
go "" $f; alive "no args"
go "" $f a:0; alive "only zero quantity"
go "" $f hello a:b:c; alive "only invalid args"

go "" $f sword:1 potion:5 shield:2 armor:3; alive "correction test"
has "total 11" "Total quantity of the 4 items: 11$"
has "item list" "Item list: \['sword', 'potion', 'shield', 'armor'\]"
has "sword 9.1%" "sword represents 9\.1%"
has "potion 45.5%" "potion represents 45\.5%"
go "" $f sword:0; alive "sword:0"
go "" $f sword:abc; alive "text quantity"
has "quantity error" "Quantity error for 'sword'"
for m in keys values update; do
    grep -q "\.$m(" $f && ok "uses $m()" || ko "uses $m()"
done

echo "== ex5 =="
f=ex5/ft_data_stream.py
go "" $f; alive "normal"
[ "$(grep -cE '^Event [0-9]+:' <<< "$out")" -eq 1000 ] \
    && ok "1000 events" || ko "1000 events"
[ "$(grep -c '^Got event from list' <<< "$out")" -eq 10 ] \
    && ok "10 consumed" || ko "10 consumed"
has "list ends empty" "Remains in list: \[\]"
grep -qE 'for .+ in consume_event\(' $f \
    && ok "consume_event used in for loop" \
    || ko "use consume_event directly in a for loop"

echo "== ex6 =="
if python3 - << 'PY'
import ast, subprocess, sys
r = subprocess.run(
    [sys.executable, "ex6/ft_data_alchemist.py"],
    capture_output=True, text=True, timeout=5)


def get(start):
    for line in r.stdout.splitlines():
        if line.startswith(start):
            return ast.literal_eval(line[len(start):].strip())
    print(f"    missing line: {start}")
    sys.exit(1)


names = get("Initial list of players:")
caps = get("New list with all names capitalized:")
only = get("New list of capitalized names only:")
scores = get("Score dict:")
high = get("High scores:")
avg = sum(scores.values()) / len(scores)
checks = {
    "capitalized list": caps == [n.capitalize() for n in names],
    "capitalized only": only == [n for n in names if n == n.capitalize()],
    "score names must be capitalized": list(scores) == caps,
    "high scores": high == {k: v for k, v in scores.items() if v > avg},
    "title": "Game Data Alchemist" in r.stdout,
}
bad = [name for name, good in checks.items() if not good]
if bad:
    print("    wrong: " + ", ".join(bad))
    sys.exit(1)
PY
then ok "comprehensions are correct"; else ko "ex6"; fi

echo "== flake8 / mypy =="
flake8 ex*/*.py && ok "flake8" || ko "flake8"
for file in ex*/*.py; do
    mypy --disallow-untyped-defs "$file" > /dev/null 2>&1 \
        && ok "mypy $file" || ko "mypy $file"
done

echo
echo "Passed: $pass   Failed: $fail"
