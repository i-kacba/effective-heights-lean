// Search packet triples in each coefficient box from an exact witness table.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>

using Triple = std::array<int, 3>;

static bool check(const Triple &triple, const std::vector<std::vector<int>> &values,
                  const std::vector<int> &primes) {
    for (std::size_t sample = 0; sample < primes.size(); ++sample) {
        int a = values[sample][triple[0]], b = values[sample][triple[1]], c = values[sample][triple[2]];
        if (std::min({a,b,c}) <= 0) {
            if (!(a == 0 || b == 0 || c == 0) || !(a == -1 || b == -1 || c == -1)) {
                return false;
            }
        } else if (std::int64_t(a) * b * c % primes[sample] != 1) {
            return false;
        }
    }
    return true;
}

static std::vector<int> inverses(int prime) {
    std::vector<int> output(prime);
    output[1] = 1;
    for (int i = 2; i < prime; ++i) {
        output[i] = prime - int(std::int64_t(prime/i)*output[prime%i] % prime);
    }
    return output;
}

static std::vector<int> pair_keys(int prime, int stride) {
    const auto inverse = inverses(prime);
    std::vector<int> output(prime * prime);
    for (int a = 1; a < prime; ++a) {
        for (int b = 1; b < prime; ++b) {
            output[a * prime + b] = stride * inverse[a * b % prime];
        }
    }
    return output;
}

int main() {
    std::cin.tie(nullptr);
    std::ios::sync_with_stdio(false);
    int box_count, label_count, sample_count;
    if (!(std::cin >> box_count >> label_count >> sample_count) || sample_count < 2) {
        return 1;
    }
    std::vector<int> primes(sample_count);
    std::vector<std::vector<int>> values(sample_count, std::vector<int>(label_count));
    for (int s = 0; s < sample_count; ++s) {
        std::cin >> primes[s];
        for (auto &value : values[s]) {
            std::cin >> value;
        }
    }
    const int p1 = primes[0], p2 = primes[1];
    const auto keys1 = pair_keys(p1, 1);
    const auto keys2 = pair_keys(p2, p1);
    std::vector<int> first_by_value(p1 * p2, -1);
    std::set<Triple> all_survivors;
    for (int box = 0; box < box_count; ++box) {
        int count;
        std::cin >> count;
        std::vector<int> labels(count);
        for (int &label : labels) {
            std::cin >> label;
        }
        std::sort(labels.begin(), labels.end());
        std::vector<int> safe;
        std::vector<int> next_by_value;
        for (const int label : labels) {
            if (values[0][label] > 0 && values[1][label] > 0) {
                const int key = values[0][label] + p1 * values[1][label];
                next_by_value.push_back(first_by_value[key]);
                first_by_value[key] = int(safe.size());
                safe.push_back(label);
            }
        }
        for (std::size_t i = 0; i < safe.size(); ++i) {
            int a = safe[i];
            const int row1 = values[0][a] * p1;
            const int row2 = values[1][a] * p2;
            for (std::size_t j = i; j < safe.size(); ++j) {
                int b = safe[j];
                const int key = keys1[row1 + values[0][b]] + keys2[row2 + values[1][b]];
                for (int k = first_by_value[key]; k >= int(j); k = next_by_value[k]) {
                    int c = safe[k];
                    if (check({a,b,c}, values, primes)) {
                        all_survivors.insert({a,b,c});
                    }
                }
            }
        }
        for (int label : safe) {
            first_by_value[values[0][label] + p1 * values[1][label]] = -1;
        }
        // Every matching triple with a zero or pole in either of the first
        // two samples must have both a zero and a pole in that sample.
        for (int s = 0; s < 2; ++s) {
            std::vector<int> zeros, poles;
            for (int label : labels) {
                if (values[s][label] == 0) zeros.push_back(label);
                if (values[s][label] == -1) poles.push_back(label);
            }
            for (int a : zeros) {
                for (int b : poles) {
                    for (int c : labels) {
                        if (check({a,b,c}, values, primes)) {
                            Triple result{a,b,c};
                            std::sort(result.begin(),result.end());
                            all_survivors.insert(result);
                        }
                    }
                }
            }
        }
    }
    for (const Triple &triple : all_survivors) {
        std::cout << triple[0] << ' ' << triple[1] << ' ' << triple[2] << '\n';
    }
}
