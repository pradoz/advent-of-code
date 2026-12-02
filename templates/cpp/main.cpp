#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

void read(const std::string& fname, std::vector<std::string>& data) {
    std::ifstream input("../" + fname);
    if (!input) {
        throw std::runtime_error("Could not open " + fname);
    }
    // TODO: parse the input for this puzzle.
    for (std::string line; std::getline(input, line);) {
        data.push_back(line);
    }
    if (input.bad()) {
        throw std::runtime_error("Could not read " + fname);
    }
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
    std::vector<std::string> data;
    read(fname, data);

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
