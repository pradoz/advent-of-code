use std::cmp::Reverse;
use std::collections::{BinaryHeap, HashMap};
use std::fs::File;
use std::io::{self, BufRead};
use std::path::Path;

fn read(fname: &str) -> Vec<usize> {
    let mut result = Vec::new();
    if let Ok(lines) = read_lines(format!("2026/day1/{fname}")) {
        for line in lines.map_while(Result::ok) {
            let num = line.parse::<usize>().expect("invalid number");
            result.push(num);
        }
    }

    result
}

fn read_lines<P>(filename: P) -> io::Result<io::Lines<io::BufReader<File>>>
where
    P: AsRef<Path>,
{
    let file = File::open(filename)?;
    Ok(io::BufReader::new(file).lines())
}

fn to_freq(data: &[usize]) -> HashMap<usize, usize> {
    let mut map = HashMap::new();

    for d in data.iter() {
        match map.get(d) {
            Some(count) => {
                map.insert(*d, count + 1);
            }
            None => {
                map.insert(*d, 1);
            }
        }
    }
    map
}

fn build_heap<T: Ord>(
    freq: HashMap<usize, usize>,
    k: usize,
    wrap: impl Fn((usize, usize)) -> T,
) -> BinaryHeap<T> {
    let mut heap = BinaryHeap::new();

    for (key, val) in freq.iter() {
        heap.push(wrap((*val, *key)));
        if heap.len() > k {
            heap.pop();
        }
    }
    heap
}

fn part1(data: &[usize]) -> usize {
    let freq = to_freq(data);
    let heap = build_heap(freq, 3, Reverse);

    heap.iter().map(|Reverse((_, x))| *x).product()
}

fn part2(data: &[usize]) -> usize {
    let freq = to_freq(data);
    let heap = build_heap(freq, 3, |x| x);

    heap.iter().map(|(_, x)| *x).product()
}

fn main() -> io::Result<()> {
    let fname = "sample.txt";
    // let fname = "input.txt"; // gitignored
    let data = read(fname);

    let part1_result = part1(&data);
    let part2_result = part2(&data);

    let part1_expected = 186276;
    let part2_expected = 193050;
    if fname == "sample.txt" {
        assert_eq!(part1_result, part1_expected, "Part 1 sample");
        assert_eq!(part2_result, part2_expected, "Part 2 sample");
    }

    println!("Part 1: {}", part1_result);
    println!("Part 2: {}", part2_result);
    Ok(())
}
