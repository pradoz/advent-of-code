[![Checks](https://github.com/pradoz/advent-of-code/actions/workflows/rust.yml/badge.svg)](https://github.com/pradoz/advent-of-code/actions/workflows/rust.yml)

# Advent of Code

One repository for every year, with independent implementations per language.

```text
.
|-- new.sh
|-- Cargo.toml                 # Rust workspace across all years
|-- CMakeLists.txt             # C++ workspace across all years
|-- .clangd                    # Uses build/compile_commands.json
|-- Cargo.lock
|-- aoc_utils/                 # Shared Rust utilities; not tied to a year
|-- templates/
|   |-- python/
|   |-- rust/
|   |-- go/
|   `-- cpp/
|-- 2025/
|   `-- day4/
|       |-- input.txt          # Shared puzzle input; gitignored
|       |-- sample.txt         # Optional local sample input; gitignored
|       |-- rust/
|       |   |-- Cargo.toml
|       |   `-- src/main.rs
|       `-- python/main.py
`-- 2026/
    `-- day1/                  # Created when an implementation is scaffolded
        |-- README.md          # Puzzle link and your notes
        |-- input.txt          # Real input; gitignored
        |-- sample.txt         # Local sample input; gitignored
        |-- python/main.py
        |-- rust/
        |-- go/
        `-- cpp/
```

Day names remain `day1`, `day2`, etc. Only create language directories you use;
you do not need four empty projects for every puzzle. Inputs live directly in
the day directory so implementations can share them. No inputs are downloaded
or overwritten by the scaffolder.

## Create an implementation

From the repository root:

```bash
./new.sh python 2026 1
./new.sh rust 2026 1
./new.sh go 2026 1
./new.sh cpp 2026 1
```

The arguments are **language, year, day**. Years start at 2015; days are 1-25.
Aliases `py`, `rs`, `golang`, and `c++` work too. Leading zeroes in day numbers
are normalized, so `01` creates `day1`. The script also works when called by
absolute path from another directory.

Each command copies that language's template and creates a day README if it
is missing. It also creates empty `sample.txt` and `input.txt` files at the day
level if they do not exist. An existing implementation is an error, not
something to replace. Existing notes, samples, and inputs are left alone.

Put the example data in `YEAR/dayN/sample.txt` and the real puzzle data in
`YEAR/dayN/input.txt`. Both stay local: `sample*.txt` and `input*.txt` are
gitignored at every depth. Adding another language reuses the same files.

Do not commit copied Advent of Code puzzle text, example inputs, or personal
inputs, including data embedded in source files or tests. Link to the puzzle
instead, and use independently written fixtures for committed tests. Ignore
rules do not remove files that Git already tracks or erase repository history.

Templates contain a `read` parsing hook, `part1` and `part2` placeholders,
separate result variables, and sample-only checks against `part1_expected` and
`part2_expected` (camelCase in Go). The initial result and expected value are
both `TODO`. Replace them with your implementation and sample answers; adjust
the data and return types as needed. These are starters, not puzzle solutions.

## Run a new implementation

Every starter defaults to `sample.txt`, matching the sample-first development
workflow. To run the real input, uncomment the adjacent `fname = "input.txt"`
assignment in the generated source. Expected-answer checks run only in sample
mode. These commands start from the repository root.

### Python

```bash
python3 2026/day1/python/main.py
```

File paths are resolved relative to the script's day directory, not the working
directory. The `read` hook receives lines including their line endings, using
`readlines()`, and its return value is passed to both parts. There is no package
to install until a solution actually needs dependencies.

### Rust

```bash
cargo run -p aoc2026-day1
cargo test -p aoc2026-day1
```

Rust packages are named `aocYEAR-dayN` to avoid collisions between years.
`*/day*/rust` workspace members are discovered automatically. Every Rust starter
can use `aoc_utils` through the workspace dependency, without a relative path in
each day manifest. The workspace requires a Rust toolchain supporting edition
2024 (Rust 1.85 or newer).

### Go

```bash
(cd 2026/day1/go && go run .)
(cd 2026/day1/go && go test ./...)
```

Each implementation is its own Go module (Go 1.22 or newer). Run it from its
language directory; sample/input paths refer to the parent day directory.
There is no root `go.work` file to update when adding a year or day.

### C++

```bash
cmake -S . -B build
cmake --build build --target aoc2026_day1
cmake --build build --target run_aoc2026_day1
```

The root CMake project discovers `YEAR/dayN/cpp/CMakeLists.txt` files and uses
unique targets such as `aoc2026_day1`. To build every C++ day, run
`cmake --build build` without a target. New day projects are discovered on the
next build; rerun the configure command if needed.

All compiler commands are recorded in one `build/compile_commands.json`.
The root `.clangd` points clangd at that database, so there is no per-day editor
configuration. Binaries are under `build/bin/`. Each `run_...` target launches
its binary from the language directory so existing sample/input paths work.

The workspace and starters require C++20 and CMake 3.16 or newer. Build artifacts stay in the
root `build/` directory, which is gitignored. Do not configure separate day-level
build directories.

## Existing 2025 solutions

The existing code was moved, not rewritten:

- Rust: `2025/dayN/src/main.rs` is now `2025/dayN/rust/src/main.rs`.
- Python: `2025/dayN/main.py` is now `2025/dayN/python/main.py`.
- Rust package `dayN` is now `aoc2025-dayN`.
- `aoc_utils` remains at the repository root.

Legacy Rust programs still read `2025/dayN/input.txt` relative to the repository
root. Legacy Python programs resolve `input.txt` and `sample.txt` relative to
their day directory, independent of the current working directory.

```bash
cargo run -p aoc2025-day4
python3 2025/day4/python/main.py
```

Keep those input files in `2025/day4/`, not inside either language directory.

## Checks

```bash
cargo test --workspace
python3 -m unittest discover -s tests -v
```

The Python tests cover scaffolding all four languages, argument validation,
calling from another directory, refusing overwrites and symlinks, preserving
shared sample/input files, Python file selection, and distinct Rust packages
across years. When Cargo, Go, CMake, and a C++ compiler are installed, they also
build and run all four generated starters in an isolated workspace. The C++
check covers unique targets across years, the shared compilation database, and
auto-discovery of newly added days. Otherwise, the build/run test is skipped.
No network access or puzzle inputs are needed.
