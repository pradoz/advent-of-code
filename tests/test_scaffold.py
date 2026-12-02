import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ScaffoldTests(unittest.TestCase):
    def setUp(self):
        # Keep automatic cleanup below tests/, not at the root of /tmp.
        self.temp = tempfile.TemporaryDirectory(prefix=".tmp-", dir=ROOT / "tests")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copy(ROOT / "new.sh", self.root)
        shutil.copy(ROOT / "Cargo.toml", self.root)
        shutil.copy(ROOT / "CMakeLists.txt", self.root)
        shutil.copytree(ROOT / "templates", self.root / "templates")
        shutil.copytree(ROOT / "aoc_utils", self.root / "aoc_utils")

    def run_scaffold(self, *args, success=True, cwd=None):
        result = subprocess.run(
            ["bash", str(self.root / "new.sh"), *args],
            cwd=cwd or self.root,
            capture_output=True,
            text=True,
        )
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout)
        return result

    def test_languages_and_metadata(self):
        for language, filename in [
            ("python", "main.py"),
            ("rust", "src/main.rs"),
            ("go", "main.go"),
            ("cpp", "main.cpp"),
        ]:
            with self.subTest(language=language):
                self.run_scaffold(language, "2026", "1")
                directory = self.root / "2026/day1" / language
                self.assertTrue((directory / filename).is_file())
                for path in directory.rglob("*"):
                    if path.is_file():
                        self.assertNotIn("@YEAR@", path.read_text())
                        self.assertNotIn("@DAY@", path.read_text())
        day = self.root / "2026/day1"
        self.assertEqual((day / "sample.txt").read_text(), "")
        self.assertEqual((day / "input.txt").read_text(), "")
        self.assertIn("https://adventofcode.com/2026/day/1", (day / "README.md").read_text())
        manifest = (day / "rust/Cargo.toml").read_text()
        self.assertIn('name = "aoc2026-day1"', manifest)
        self.assertIn("aoc_utils.workspace = true", manifest)
        self.assertIn("/2026/day1/go", (day / "go/go.mod").read_text())

    def test_aliases_leading_zeroes_and_foreign_working_directory(self):
        for language, canonical, day in [
            ("py", "python", "01"), ("rs", "rust", "02"),
            ("golang", "go", "03"), ("c++", "cpp", "04"),
        ]:
            self.run_scaffold(language, "2027", day, cwd=self.root / "templates")
            self.assertTrue((self.root / f"2027/day{int(day)}/{canonical}").is_dir())
        result = self.run_scaffold("--help")
        self.assertIn("Usage:", result.stdout)

    def test_invalid_arguments_do_not_generate_files(self):
        baseline = set(self.root.iterdir())
        for args in [
            (), ("rust",), ("java", "2026", "1"), ("rust", "2026", "0"),
            ("rust", "2026", "26"), ("rust", "2026", "../1"),
            ("rust", "2014", "1"), ("rust", "../../outside", "1"),
        ]:
            with self.subTest(args=args):
                self.run_scaffold(*args, success=False)
                self.assertEqual(set(self.root.iterdir()), baseline)

    def test_existing_implementation_and_shared_files_are_preserved(self):
        self.run_scaffold("python", "2026", "1")
        day = self.root / "2026/day1"
        solution = day / "python/main.py"
        solution.write_text("# my solution\n")
        (day / "input.txt").write_text("private input\n")
        (day / "sample.txt").write_text("sample input\n")
        (day / "README.md").write_text("my notes\n")
        self.run_scaffold("python", "2026", "1", success=False)
        self.run_scaffold("rust", "2026", "1")
        self.assertEqual(solution.read_text(), "# my solution\n")
        self.assertEqual((day / "input.txt").read_text(), "private input\n")
        self.assertEqual((day / "sample.txt").read_text(), "sample input\n")
        self.assertEqual((day / "README.md").read_text(), "my notes\n")

    def test_python_sample_first_selection_and_assertions(self):
        self.run_scaffold("python", "2026", "1")
        day = self.root / "2026/day1"
        solution = day / "python/main.py"
        sample = ["sample input\n"]
        real = ["real input\n", "second line\n"]
        source = solution.read_text().replace('return "TODO"', 'return repr(data)', 1)
        expected_assignment = f"part1_expected = {repr(sample)!r}"
        source = source.replace('part1_expected = "TODO"', expected_assignment)
        solution.write_text(source)
        (day / "input.txt").write_text("".join(real))
        (day / "sample.txt").write_text("".join(sample))

        def run():
            return subprocess.run(
                [sys.executable, str(solution)], cwd=self.root / "templates",
                capture_output=True, text=True,
            )

        result = run()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, f"Part 1: {sample!r}\nPart 2: TODO\n")
        source = source.replace(expected_assignment, 'part1_expected = "wrong"')
        solution.write_text(source)
        result = run()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("AssertionError", result.stderr)

        source = source.replace('# fname = "input.txt"', 'fname = "input.txt"')
        solution.write_text(source)
        result = run()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, f"Part 1: {real!r}\nPart 2: TODO\n")
        (day / "input.txt").unlink()
        result = run()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("FileNotFoundError", result.stderr)

    def test_symlinked_input_files_are_rejected(self):
        outside = self.root / "outside.txt"
        outside.write_text("preserve me\n")
        for number, filename in enumerate(("sample.txt", "input.txt"), start=1):
            day = self.root / f"2026/day{number}"
            day.mkdir(parents=True)
            (day / filename).symlink_to(outside)
            self.run_scaffold("python", "2026", str(number), success=False)
            self.assertFalse((day / "python").exists())
        self.assertEqual(outside.read_text(), "preserve me\n")

    def test_same_day_in_different_years_has_distinct_rust_packages(self):
        for year in ("2026", "2027"):
            self.run_scaffold("rust", year, "1")
        packages = [
            re.search(r'^name = "([^"]+)"$', (self.root / year / "day1/rust/Cargo.toml").read_text(), re.M).group(1)
            for year in ("2026", "2027")
        ]
        self.assertEqual(packages, ["aoc2026-day1", "aoc2027-day1"])

    def test_symlinked_paths_are_rejected(self):
        outside = self.root / "outside"
        outside.mkdir()
        (self.root / "2026").symlink_to(outside, target_is_directory=True)
        self.run_scaffold("python", "2026", "1", success=False)
        self.assertEqual(list(outside.iterdir()), [])

    @unittest.skipUnless(shutil.which("c++"), "Reader test requires C++")
    def test_cpp_reader_populates_caller_data_and_reports_missing_files(self):
        self.run_scaffold("cpp", "2026", "1")
        day = self.root / "2026/day1"
        (day / "sample.txt").write_text("alpha\n\nbeta\n")
        source = (day / "cpp/main.cpp").read_text().split("int main() {", 1)[0]
        check = self.root / "read_check.cpp"
        check.write_text(source + r'''
#include <cassert>
int main() {
    std::vector<std::string> data;
    read("sample.txt", data);
    assert((data == std::vector<std::string>{"alpha", "", "beta"}));
    std::vector<std::string> empty;
    read("input.txt", empty);
    assert(empty.empty());
    bool failed = false;
    try {
        read("missing.txt", data);
    } catch (const std::runtime_error& error) {
        failed = true;
        assert(std::string(error.what()) == "Could not open missing.txt");
    }
    assert(failed);
}
''')
        executable = self.root / "read_check"
        for command in [
            ["c++", "-std=c++20", str(check), "-o", str(executable)],
            [str(executable)],
        ]:
            result = subprocess.run(
                command, cwd=day / "cpp", capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(result.returncode, 0, result.stderr)

    @unittest.skipUnless(
        all(shutil.which(tool) for tool in ("cargo", "go", "cmake", "c++")),
        "Smoke tests require Rust, Go, CMake, and C++",
    )
    def test_generated_programs_build_and_run(self):
        for language in ("python", "rust", "go", "cpp"):
            self.run_scaffold(language, "2026", "1")
        # Exercise automatic workspace discovery and names across years.
        self.run_scaffold("rust", "2027", "1")
        self.run_scaffold("cpp", "2027", "1")
        env = dict(os.environ, GOWORK="off", GOPROXY="off", GOSUMDB="off")

        def run(command, cwd=self.root, input=None):
            result = subprocess.run(
                command, cwd=cwd, env=env, input=input,
                capture_output=True, text=True, timeout=120,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            return result.stdout

        day = self.root / "2026/day1"
        (day / "input.txt").write_text("real input\n")
        (day / "sample.txt").write_text("sample input\n")
        metadata = json.loads(run(["cargo", "metadata", "--offline", "--format-version", "1", "--no-deps"]))
        names = {package["name"] for package in metadata["packages"]}
        self.assertEqual(names, {"aoc_utils", "aoc2026-day1", "aoc2027-day1"})
        build = self.root / "build"
        run(["cmake", "-S", str(self.root), "-B", str(build)])
        run(["cmake", "--build", str(build)])
        database = json.loads((build / "compile_commands.json").read_text())
        self.assertEqual(
            {Path(entry["file"]) for entry in database},
            {day / "cpp/main.cpp", self.root / "2027/day1/cpp/main.cpp"},
        )
        self.assertTrue((build / "bin/aoc2027_day1").is_file())
        output = run(["cmake", "--build", str(build), "--target", "run_aoc2026_day1"])
        self.assertIn("Part 1: TODO\nPart 2: TODO\n", output)
        for command, cwd in [
            ([sys.executable, str(day / "python/main.py")], self.root),
            (["cargo", "run", "--offline", "--quiet", "-p", "aoc2026-day1"], self.root),
            (["go", "run", "."], day / "go"),
            ([str(build / "bin/aoc2026_day1")], day / "cpp"),
        ]:
            with self.subTest(command=command):
                self.assertEqual(run(command, cwd), "Part 1: TODO\nPart 2: TODO\n")

        # A new day must join the shared database on the next build.
        self.run_scaffold("cpp", "2028", "2")
        run(["cmake", "--build", str(build)])
        database = json.loads((build / "compile_commands.json").read_text())
        self.assertEqual(len(database), 3)
        self.assertIn(self.root / "2028/day2/cpp/main.cpp", {Path(entry["file"]) for entry in database})
        self.assertTrue((build / "bin/aoc2028_day2").is_file())


if __name__ == "__main__":
    unittest.main()
