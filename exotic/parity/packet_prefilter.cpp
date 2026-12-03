// Given a prime and distinct pairs (u,u^{-1}), return the indices participating
// in some triple with product 1, allowing repeated indices.
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>

int main() {
    std::ios::sync_with_stdio(false);
    std::uint64_t prime;
    std::size_t count;
    if (!(std::cin >> prime >> count)) {
        return 2;
    }

    std::unordered_map<std::uint64_t, std::size_t> indices;
    indices.reserve(count);
    std::vector<std::uint64_t> inverses(count);
    for (std::size_t i = 0; i < count; ++i) {
        std::uint64_t value;
        if (!(std::cin >> value >> inverses[i]) || !indices.emplace(value, i).second) {
            return 2;
        }
    }

    std::vector<bool> active(count, false);
    for (std::size_t i = 0; i < count; ++i) {
        for (std::size_t j = i; j < count; ++j) {
            const auto key = static_cast<std::uint64_t>(
                static_cast<__uint128_t>(inverses[i]) * inverses[j] % prime
            );
            const auto third = indices.find(key);
            if (third != indices.end()) {
                active[i] = active[j] = active[third->second] = true;
            }
        }
    }
    for (std::size_t i = 0; i < count; ++i) {
        if (active[i]) {
            std::cout << i << '\n';
        }
    }
}
