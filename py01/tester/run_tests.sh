#!/usr/bin/env bash
# Tester for the "Code Cultivation" Python module (ex0 .. ex6).
# Usage: ./run_tests.sh [-r PROJECT_DIR] [ex0 ex3 ... | 0 3 ... | all]
#   -r DIR   folder that contains ex0/ ex1/ ... (default: current folder)
#   -h       show this help
# Keep this tester OUTSIDE your repository: only the subject files are
# supposed to be submitted.

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$PWD"
ALL=(ex0 ex1 ex2 ex3 ex4 ex5 ex6)

usage() { sed -n '2,7p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; }

wanted=()
while [ $# -gt 0 ]; do
	case "$1" in
		-h|--help) usage; exit 0 ;;
		-r|--root)
			[ -n "${2:-}" ] || { echo "-r needs a folder"; exit 2; }
			ROOT="$2"; shift ;;
		all) wanted=("${ALL[@]}") ;;
		ex[0-6]) wanted+=("$1") ;;
		[0-6]) wanted+=("ex$1") ;;
		*) echo "unknown argument: $1"; usage; exit 2 ;;
	esac
	shift
done
[ ${#wanted[@]} -gt 0 ] || wanted=("${ALL[@]}")

[ -d "$ROOT" ] || { echo "folder not found: $ROOT"; exit 2; }
ROOT="$(cd "$ROOT" && pwd)"

if ! python3 -c 'import sys; sys.exit(sys.version_info < (3, 10))' 2>/dev/null
then
	echo "Python 3.10+ is required (python3 --version)"; exit 2
fi

if [ -t 1 ]; then B=$'\033[1m'; G=$'\033[1;32m'; R=$'\033[1;31m'; N=$'\033[0m'
else B=""; G=""; R=""; N=""; fi

echo "${B}Code Cultivation tester${N} - project: $ROOT"
results=()
failed=0
for ex in "${wanted[@]}"; do
	python3 -B "$HERE/test_$ex.py" "$ROOT"
	if [ $? -eq 0 ]; then
		results+=("  ${G}OK${N}  $ex")
	else
		results+=("  ${R}KO${N}  $ex"); failed=$((failed + 1))
	fi
done

echo
echo "${B}================ SUMMARY ================${N}"
printf '%s\n' "${results[@]}"
if [ "$failed" -eq 0 ]; then
	echo "${G}All selected exercises passed.${N}"
	echo "(warnings are advice only; flake8/mypy results above matter too)"
	exit 0
fi
echo "${R}$failed exercise(s) failed.${N}"
exit 1
