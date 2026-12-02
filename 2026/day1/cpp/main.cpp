#include <fstream>
#include <iostream>
#include <queue>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>

using Entry = std::pair<unsigned int, unsigned int>;
using MinPrioQueue =
    std::priority_queue<Entry, std::vector<Entry>, std::greater<Entry>>;
using MaxPrioQueue =
    std::priority_queue<Entry, std::vector<Entry>, std::less<Entry>>;

void read(const std::string fname, std::vector<unsigned int> &data) {
  std::ifstream input("../" + fname);
  if (!input) {
    throw std::runtime_error("Could not open " + fname);
  }
  for (std::string line; std::getline(input, line);) {
    data.push_back(std::stoul(line));
  }
  if (input.bad()) {
    throw std::runtime_error("Could not read " + fname);
  }
}

std::unordered_map<unsigned int, unsigned int>
to_freq(const std::vector<unsigned int> &data) {
  std::unordered_map<unsigned int, unsigned int> freq;
  for (const auto d : data) {
    if (!freq.contains(d)) {
      freq[d] = 1;
    } else {
      ++freq[d];
    }
  }
  return freq;
}

template <typename Queue>
Queue build_prio_queue(const std::unordered_map<unsigned int, unsigned int> &freq,
                 unsigned int k = 3) {
  Queue q;

  for (const auto &[key, val] : freq) {
    q.emplace(val, key);
    if (q.size() > k)
      q.pop();
  }

  return q;
}

const unsigned int part1(const std::vector<unsigned int> &data) {
  const auto freq = to_freq(data);
  auto q = build_prio_queue<MinPrioQueue>(freq);

  unsigned int result = 1;
  while (!q.empty()) {
    result *= q.top().second;
    q.pop();
  }

  return result;
}

const unsigned int part2(const std::vector<unsigned int> &data) {
  const auto freq = to_freq(data);
  auto q = build_prio_queue<MaxPrioQueue>(freq);

  unsigned int result = 1;
  while (!q.empty()) {
    result *= q.top().second;
    q.pop();
  }

  return result;
}

int main() {
  std::string fname = "sample.txt";
  // fname = "input.txt"; // gitignored
  std::vector<unsigned int> data;
  read(fname, data);
  std::cout << "[";
  for (const auto d : data)
    std::cout << d << " ";
  std::cout << "]" << std::endl;

  const auto part1_result = part1(data);
  const auto part2_result = part2(data);

  const unsigned int part1_expected = 186276;
  const unsigned int part2_expected = 193050;
  if (fname == "sample.txt" && (part1_result != part1_expected ||
  part2_result != part2_expected)) {
      std::cerr << "Sample results do not match expected values\n";
      return 1;
  }

  std::cout << "Part 1: " << part1_result << "\n";
  std::cout << "Part 2: " << part2_result << "\n";
}
