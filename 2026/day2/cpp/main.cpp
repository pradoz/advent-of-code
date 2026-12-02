#include <cstdio>
#include <fstream>
#include <iostream>
#include <optional>
#include <string>
#include <string_view>
#include <unordered_map>

constexpr std::string_view TRACK = "roygbv";

void read(std::string fname, std::string &data) {
    std::ifstream input("../" + fname);
    if (!input) {
        throw std::runtime_error("Could not open " + fname);
    }
    std::getline(input, data);
    if (input.bad()) {
        throw std::runtime_error("Could not read " + fname);
    }
}

const unsigned int advance(const char curr, const char next) {
    const unsigned int curr_pos = TRACK.find(curr);
    const unsigned int next_pos = TRACK.find(next);
    return (next_pos > curr_pos) ? next_pos - curr_pos
                                 : TRACK.size() - curr_pos + next_pos;
}

const unsigned int part1(const std::string &data) {
    char curr_waypoint = TRACK[0];
    unsigned int distance = 0;

    for (size_t i = 0; i < data.size(); ++i) {
        const char next_waypoint = data[i];
        distance += advance(curr_waypoint, next_waypoint);
        curr_waypoint = next_waypoint;
    }
    return distance;
}

void populate_freq(const std::string &data,
                   std::unordered_map<char, unsigned int> &freq) {
    for (size_t i = 0; i < data.size(); ++i) {
        if (!freq.contains(data[i])) {
            freq[data[i]] = 1;
        } else {
            ++freq[data[i]];
        }
    }
}

std::optional<char>
next_furthest(const char curr_waypoint,
              const std::unordered_map<char, unsigned int> freq) {

    unsigned int furthest = 0;
    std::optional<char> next_waypoint;

    for (const auto &[color, count] : freq) {
        if (count == 0) {
            continue;
        }

        const auto distance = advance(curr_waypoint, color);
        if (distance > furthest) {
            furthest = distance;
            next_waypoint = color;
        }
    }

    return next_waypoint;
}

const unsigned int part2(const std::string &data) {
    char curr_waypoint = TRACK[0];
    unsigned int distance = 0;
    std::unordered_map<char, unsigned int> freq(TRACK.size());
    populate_freq(data, freq);

    for (size_t i = 0; i < data.size(); ++i) {
        const char next_waypoint = next_furthest(curr_waypoint, freq).value();
        --freq[next_waypoint];
        distance += advance(curr_waypoint, next_waypoint);
        curr_waypoint = next_waypoint;
    }
    return distance;
}

int main() {
    std::string fname = "sample.txt";
    // fname = "input.txt"; // gitignored
    std::string data;
    read(fname, data);
    std::printf("data: %s\n", data.c_str());

    const auto part1_result = part1(data);
    const auto part2_result = part2(data);

    // const std::string part1_expected = 16;
    // const std::string part2_expected = 32;
    // if (fname == "sample.txt" &&
    //     (part1_result != part1_expected || part2_result != part2_expected)) {
    //   std::cerr << "Sample results do not match expected values\n";
    //   return 1;
    // }

    std::cout << "Part 1: " << part1_result << "\n";
    std::cout << "Part 2: " << part2_result << "\n";
}
