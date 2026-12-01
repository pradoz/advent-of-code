#!/usr/bin/env bash
set -euo pipefail

usage() {
    printf "Usage: %s LANGUAGE YEAR DAY\nLanguages: python (py), rust (rs), go (golang), cpp (c++)\nExample: %s rust 2026 1\n" "$0" "$0"
}
fail() { printf "Error: %s\n" "$*" >&2; exit 1; }

if [[ ${1:-} == --help || ${1:-} == -h ]]; then usage; exit 0; fi
if [[ $# -ne 3 ]]; then usage >&2; exit 2; fi

case "$1" in
    python|py) language=python ;;
    rust|rs) language=rust ;;
    go|golang) language=go ;;
    cpp|c++) language=cpp ;;
    *) fail "Unsupported language: $1" ;;
esac
[[ $2 =~ ^[0-9]{4}$ ]] || fail "YEAR must be four digits, starting at 2015"
[[ $3 =~ ^[0-9]{1,2}$ ]] || fail "DAY must be an integer from 1 to 25"
year=$((10#$2))
day=$((10#$3))
(( year >= 2015 )) || fail "YEAR must be 2015 or later"
(( day >= 1 && day <= 25 )) || fail "DAY must be from 1 to 25"

root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
day_dir="$root/$year/day$day"
destination="$day_dir/$language"
for path in "$root/$year" "$day_dir" "$destination" "$day_dir/README.md" "$day_dir/sample.txt" "$day_dir/input.txt"; do
    [[ ! -L $path ]] || fail "Refusing symlink: $path"
done
[[ ! -e $destination ]] || fail "Already exists: $destination (nothing overwritten)"

mkdir -p -- "$day_dir"
mkdir -- "$destination"
cp -R -- "$root/templates/$language/." "$destination/"
for name in Cargo.toml go.mod CMakeLists.txt; do
    file="$destination/$name"
    if [[ -f $file ]]; then
        sed -e "s/@YEAR@/$year/g" -e "s/@DAY@/$day/g" "$file" > "$file.tmp"
        mv -- "$file.tmp" "$file"
    fi
done
if [[ ! -e $day_dir/README.md ]]; then
    printf "# Advent of Code %s - Day %s\n\nProblem: https://adventofcode.com/%s/day/%s\n" "$year" "$day" "$year" "$day" > "$day_dir/README.md"
fi
for name in sample.txt input.txt; do
    if [[ ! -e $day_dir/$name ]]; then
        touch -- "$day_dir/$name"
    fi
done
printf "Created %s/day%s/%s\n" "$year" "$day" "$language"
printf "Sample: %s/day%s/sample.txt (gitignored)\nInput: %s/day%s/input.txt (gitignored)\n" "$year" "$day" "$year" "$day"
