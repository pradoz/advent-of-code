#include <fstream>
#include <iostream>
#include <string>
#include <vector>

std::vector<std::string> read(std::istream& input) {
    // TODO: parse the input for this puzzle.
    std::vector<std::string> lines;
    std::string line;
    while (std::getline(input, line)) {
        lines.push_back(line);
    }
    return lines;
}

std::string part1(const std::vector<std::string>&) {
    // TODO: implement part 1.
    return "TODO";
}

std::string part2(const std::vector<std::string>&) {
    // TODO: implement part 2.
    return "TODO";
}

int main() {
    std::string fname = "sample.txt";
    // fname = "input.txt"; // gitignored
    std::ifstream input("../" + fname);
    if (!input) {
        std::cerr << "Could not open " << fname << "\n";
        return 1;
    }
    const auto data = read(input);
    if (input.bad()) {
        std::cerr << "Could not read " << fname << "\n";
        return 1;
    }

    const auto part1_result = part1(data);
    const auto part2_result = part2(data);

    const std::string part1_expected = "TODO";
    const std::string part2_expected = "TODO";
    if (fname == "sample.txt" && (part1_result != part1_expected || part2_result != part2_expected)) {
        std::cerr << "Sample results do not match expected values\n";
        return 1;
    }

    std::cout << "Part 1: " << part1_result << "\n";
    std::cout << "Part 2: " << part2_result << "\n";
}
