#pragma once
#include <array>
#include <cstdint>
#include <stdexcept>
#include <string>
#include <vector>

using I = std::int64_t;
struct Point { I x, y; };
constexpr Point infinity{-1, 0};

struct Curve {
    I n, p;

    I reduce(I x) const {
        x %= p;
        return x < 0 ? x + p : x;
    }

    I inverse(I x) const {
        if (x == 0) throw std::runtime_error("zero inverse");
        I result = 1;
        for (I power = p - 2; power; power >>= 1) {
            if (power & 1) result = result * x % p;
            x = x * x % p;
        }
        return result;
    }

    I integer(const std::string& s) const {
        I value = 0;
        for (char c : s) {
            if (c != '-') value = (10 * value + c - '0') % p;
        }
        return s.front() == '-' ? reduce(-value) : value;
    }

    Point read(const std::string& x, const std::string& y) const {
        auto sep = x.find('/');
        I denominator = sep == std::string::npos ? 1 : integer(x.substr(sep + 1));
        if (denominator == 0) return infinity;
        auto fraction = [this](const std::string& s) {
            auto k = s.find('/');
            I a = integer(s.substr(0, k));
            return k == std::string::npos ? a : a * inverse(integer(s.substr(k + 1))) % p;
        };
        return {fraction(x), fraction(y)};
    }

    Point add(Point u, Point v) const {
        if (u.x < 0) return v;
        if (v.x < 0) return u;
        I slope;
        if (u.x == v.x) {
            if (reduce(u.y + v.y) == 0) return infinity;
            slope = reduce(3 * (u.x * u.x % p) - n*n) * inverse(reduce(2*u.y)) % p;
        } else {
            slope = reduce(v.y - u.y) * inverse(reduce(v.x - u.x)) % p;
        }
        I x = reduce(slope*slope - u.x - v.x);
        return {x, reduce(slope*(u.x-x) - u.y)};
    }

    std::vector<Point> multiples(Point g, int radius) const {
        Point step = add(g, g);
        std::vector<Point> result(2*radius + 1, infinity);
        for (int i = 1; i <= radius; ++i) {
            Point point = add(result[radius+i-1], step);
            result[radius+i] = point;
            result[radius-i] = {point.x, reduce(-point.y)};
        }
        return result;
    }
};

using Label = std::array<int, 3>;

I midpoint(I x, I z, I p) {
    I sum = x + z;
    I half = (sum + (sum & 1)*p) / 2;
    return half < p ? half : half - p;
}

bool passes(I x, I y, I z, I p) {
    int poles = (x < 0) + (y < 0) + (z < 0);
    if (poles) return poles == 3 || (poles == 2 && p % 8 != 3);
    I t = x + z - 2*y;
    return t == 0 || t == p || t == -p;
}

