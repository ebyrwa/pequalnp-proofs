// Signing dictionary and necessary cuts from the archived 38-term proof.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <functional>
#include <iostream>
#include <numeric>
#include <set>
#include <tuple>
#include <vector>
using namespace std;
using Vec = array<int, 16>;
using Col = array<int, 6>;
using Mask = unsigned;
array<Col, 16> A;
vector<Mask> cuts, blocks;
vector<vector<int>> rows;
vector<Vec> actions;
Mask singles = 0;
int pc(Mask m) { return popcount(m); }
int mass(const Vec &x, Mask m) {
  int s = 0;
  while (m) {
    int i = countr_zero(m);
    s += x[i];
    m &= m - 1;
  }
  return s;
}
void geometry() {
  for (int i = 0; i < 16; i++) {
    A[i][0] = 1;
    int count = 0;
    for (int j = 1; j <= 4; j++) {
      int bit = (i >> (4 - j)) & 1;
      A[i][j] = 1 - 2 * bit;
      count += bit;
    }
    A[i][5] = count % 2 ? 1 : -1;
    count += (A[i][5] < 0);
    if (count != 3)
      singles |= 1u << i;
  }
  set<Mask> all;
  for (int code = 0; code < 117649; code++) {
    Col w{};
    int a = code;
    for (int &t : w) {
      t = a % 7 - 3;
      a /= 7;
    }
    if (accumulate(w.begin(), w.end(), 0) == 0)
      continue;
    Mask b = 0;
    for (int i = 0; i < 16; i++)
      if (inner_product(w.begin(), w.end(), A[i].begin(), 0) != 0)
        b |= 1u << i;
    all.insert(b);
  }
  vector<Mask> sorted(all.begin(), all.end());
  sort(sorted.begin(), sorted.end(),
       [](Mask a, Mask b) { return pair(pc(a), a) < pair(pc(b), b); });
  for (Mask b : sorted)
    if (none_of(cuts.begin(), cuts.end(),
                [&](Mask s) { return (b & s) == s; })) {
      cuts.push_back(b);
      rows.emplace_back();
      for (int i = 0; i < 16; i++)
        if (b >> i & 1)
          rows.back().push_back(i);
      if (pc(b) == 6)
        blocks.push_back(b);
    }
  assert(cuts.size() == 127 && blocks.size() == 16 && pc(singles) == 6);
  for (int i = 0; i < 16; i++)
    for (int j = 0; j < 16; j++) {
      int c = 0;
      for (auto m : blocks)
        c += ((m >> i) & (m >> j) & 1);
      assert(c == (i == j ? 6 : 2));
    }
  array<int, 6> p = {0, 1, 2, 3, 4, 5};
  do {
    Vec g;
    for (int i = 0; i < 16; i++) {
      Col v;
      for (int j = 0; j < 6; j++)
        v[j] = A[i][p[0]] * A[i][p[j]];
      auto it = find(A.begin(), A.end(), v);
      assert(it != A.end());
      g[i] = it - A.begin();
    }
    actions.push_back(g);
  } while (next_permutation(p.begin(), p.end()));
}
