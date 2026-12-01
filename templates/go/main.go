package main

import (
	"fmt"
	"os"
)

func read(input []byte) string {
	// TODO: parse the input for this puzzle.
	return string(input)
}

func part1(data string) string {
	// TODO: implement part 1.
	return "TODO"
}

func part2(data string) string {
	// TODO: implement part 2.
	return "TODO"
}

func main() {
	fname := "sample.txt"
	// fname = "input.txt" // gitignored
	input, err := os.ReadFile("../" + fname)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	data := read(input)

	part1Result := part1(data)
	part2Result := part2(data)

	part1Expected := "TODO"
	part2Expected := "TODO"
	if fname == "sample.txt" && (part1Result != part1Expected || part2Result != part2Expected) {
		fmt.Fprintln(os.Stderr, "Sample results do not match expected values")
		os.Exit(1)
	}

	fmt.Printf("Part 1: %s\n", part1Result)
	fmt.Printf("Part 2: %s\n", part2Result)
}
