#include "geometry.hpp"
#include <cstdint>
#include <fstream>
#include <map>

using Key = uint64_t;
set<Key> representatives;
vector<int> singletonLabels, balancedLabels;
Vec counts{};
struct Bound {
  int prefix;
  int target;
};
struct Interval {
  vector<Bound> lower, upper;
};
array<Interval, 10> limits;
int balancedTotal;
long long rawCount = 0;
vector<Vec> stabilizer;

int prefixSum(int mask) {
  int n = 0;
  while (mask) {
    int j = countr_zero((unsigned)mask);
    n += counts[balancedLabels[j]];
    mask &= mask - 1;
  }
  return n;
}
void balanced(int j, int remaining) {
  int lo = 0, hi = remaining;
  for (auto [m, limit] : limits[j].lower)
    lo = max(lo, limit - prefixSum(m));
  for (auto [m, limit] : limits[j].upper)
    hi = min(hi, limit - prefixSum(m));
  if (j == 9)
    lo = max(lo, remaining);
  for (int n = lo; n <= hi; n++) {
    counts[balancedLabels[j]] = n;
    if (j < 9) {
      balanced(j + 1, remaining - n);
      continue;
    }
    for (auto m : cuts)
      if (mass(counts, m) < 13)
        goto next;
    rawCount++;
    for (const auto &g : stabilizer) {
      for (int k = 0; k < 16; k++) {
        if (counts[g[k]] < counts[k])
          goto next;
        if (counts[g[k]] > counts[k])
          break;
      }
    }
    {
      Key key = 0;
      for (int a : counts) {
        assert(a < 16);
        key = (key << 4) | a;
      }
      representatives.insert(key);
    }
  next:;
  }
  counts[balancedLabels[j]] = 0;
}
void chooseBalanced() {
  stabilizer.clear();
  for (const auto &g : actions)
    if (all_of(singletonLabels.begin(), singletonLabels.end(),
               [&](int i) { return counts[g[i]] == counts[i]; }))
      stabilizer.push_back(g);
  for (auto &interval : limits) {
    interval.lower.clear();
    interval.upper.clear();
  }
  for (auto m : blocks) {
    int needed = 13 - mass(counts, m & singles);
    if (needed <= 0)
      continue;
    if (needed > balancedTotal)
      return;
    int selected = 0;
    for (int j = 0; j < 10; j++)
      if (m >> balancedLabels[j] & 1)
        selected |= 1 << j;
    if (!selected)
      return;
    int i = bit_width((unsigned)selected) - 1;
    limits[i].lower.push_back({selected ^ (1 << i), needed});
    int excluded = 1023 ^ selected;
    if (excluded) {
      i = bit_width((unsigned)excluded) - 1;
      limits[i].upper.push_back({excluded ^ (1 << i), balancedTotal - needed});
    }
  }
  balanced(0, balancedTotal);
}
void singleton(int j, int minimum, int left) {
  if (j == 5) {
    if (left >= minimum) {
      counts[singletonLabels[j]] = left;
      chooseBalanced();
    }
    return;
  }
  for (int n = minimum; n * (6 - j) <= left; n++) {
    counts[singletonLabels[j]] = n;
    singleton(j + 1, n, left - n);
  }
}
int main() {
  geometry();
  for (int i = 0; i < 16; i++)
    (singles >> i & 1 ? singletonLabels : balancedLabels).push_back(i);
  ofstream geo("geometry.in");
  geo << singles << " " << cuts.size() << "\n";
  for (const auto &a : A) {
    for (int z : a)
      geo << z << " ";
    geo << "\n";
  }
  for (auto m : cuts)
    geo << m << "\n";
  for (int s = 27; s <= 29; s++) {
    balancedTotal = 41 - s;
    singleton(0, 0, s);
  }
  cout << representatives.size() << "\n";
  for (Key k : representatives) {
    Vec z{};
    for (int i = 15; i >= 0; i--) {
      z[i] = k & 15;
      k >>= 4;
    }
    for (int n : z)
      cout << n << " ";
    cout << "\n";
  }
  cerr << "Sorted singleton margins with 127 cuts: " << rawCount << " raw, "
       << representatives.size() << " orbits.\n";
}
