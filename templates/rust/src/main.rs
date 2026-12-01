use std::fs;
use std::io;
use std::path::Path;

fn read(input: &str) -> Vec<String> {
    // TODO: parse the input for this puzzle.
    input.lines().map(String::from).collect()
}

fn part1(_data: &[String]) -> &'static str {
    // TODO: implement part 1.
    "TODO"
}

fn part2(_data: &[String]) -> &'static str {
    // TODO: implement part 2.
    "TODO"
}

fn main() -> io::Result<()> {
    let fname = "sample.txt";
    // let fname = "input.txt"; // gitignored
    let path = Path::new(env!("CARGO_MANIFEST_DIR")).join("..").join(fname);
    let data = read(&fs::read_to_string(path)?);

    let part1_result = part1(&data);
    let part2_result = part2(&data);

    let part1_expected = "TODO";
    let part2_expected = "TODO";
    if fname == "sample.txt" {
        assert_eq!(part1_result, part1_expected, "Part 1 sample");
        assert_eq!(part2_result, part2_expected, "Part 2 sample");
    }

    println!("Part 1: {}", part1_result);
    println!("Part 2: {}", part2_result);
    Ok(())
}
