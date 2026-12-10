#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
using Row = array<int, 16>;
using Hist = array<int, 8>;
using Vec = array<int, 6>;
using Four = array<int, 4>;
constexpr int sm = 33047;
int vectors[16], columns[16][6];
int tag;
int mass(const Row &x, int m) {
  int h = 0;
  for (; m; m &= m - 1)
    h += x[countr_zero((unsigned)m)];
  return h;
}
vector<int> realCuts, binCuts;
vector<Four> shapes[17];
struct Checker {
  array<Row, 4> heavy;
  Row x, o;
  Hist h, ev;
  int axis, id, signLoss, slot[4][2]{};
  Row group[4]{};
  vector<Row> opt[4];
  int order[4];
  long long nodes = 0, limit;
  Checker(array<Row, 4> heavy, Row x, Row o, Hist h, Hist ev, int axis, int id,
          long long limit)
      : heavy(heavy), x(x), o(o), h(h), ev(ev), axis(axis), id(id),
        limit(limit) {
    int b = 1 << (2 - axis);
    for (int i = 0; i < 8; i++) {
      int a = i & b ? 1 : 0, k = 0;
      for (int j = 0; j < 3; j++)
        if (j != axis)
          k = 2 * k + (i >> (2 - j) & 1);
      slot[k][a] = h[i] - ev[i];
    }

    signLoss = (h[7] + ev[7] - 27) / 2;
    assert(signLoss <= 1);
  }
  void generate(int c) {
    Row z{};
    int cap[17][2]{};
    for (int i = 15; i >= 0; i--) {
      cap[i][0] = cap[i + 1][0];
      cap[i][1] = cap[i + 1][1];
      cap[i][sm >> i & 1] += o[i];
    }
    auto rec = [&](auto &&self, int i, int s, int b, int code) -> void {
      if (s < 0 || b < 0 || s > cap[i][1] || b > cap[i][0])
        return;
      if (i == 16) {
        if (code != 32)
          return;
        for (int m : realCuts) {
          int k = mass(x, m);
          if (k < 13 || k > 15)
            continue;
          int n = mass(z, m) + mass(heavy[c], m);
          bool ok = false;
          for (auto f : shapes[k])
            if (n == f[c]) {
              ok = true;
              break;
            }
          if (!ok)
            return;
        }
        for (int m : binCuts)
          if (mass(o, m) == 12 && mass(z, m) > 7)
            return;
        opt[c].push_back(z);
        return;
      }
      int side = sm >> i & 1, maxUse = min(o[i], side ? s : b);
      for (int n = 0; n <= maxUse; n++) {
        z[i] = n;
        self(self, i + 1, s - side * n, b - (1 - side) * n,
             code ^ ((n & 1) ? vectors[i] : 0));
      }
      z[i] = 0;
    };
    rec(rec, 0, slot[c][1], slot[c][0], 0);
  }
  bool moment() {
    vector<pair<int, int>> B;
    for (int i = 0; i < 16; i++)
      if (!(sm >> i & 1)) {
        for (int k = 0; k < group[3][i]; k++)
          B.push_back({i, 1});
        for (int k = 0; k < heavy[3][i]; k++)
          B.push_back({i, 2});
      }
    int singles[6];
    for (int i = 0; i < 16; i++)
      if (sm >> i & 1) {
        int sign = accumulate(columns[i], columns[i] + 6, 0) > 0 ? 1 : -1;
        for (int j = 0; j < 6; j++)
          if (sign * columns[i][j] < 0)
            singles[j] = i;
      }
    for (int bits = 0; bits < (1 << (int)B.size()); bits++) {
      int sumLoss = 0;
      bool ok = true;
      for (int j = 0; j < 6; j++) {
        int rhs = 9;
        for (int k = 0; k < (int)B.size(); k++)
          rhs +=
              (bits >> k & 1 ? 1 : -1) * B[k].second * columns[B[k].first][j];
        int i = singles[j];
        int actual = 2 * (group[3][i] + 2 * heavy[3][i]);
        int diff = actual - rhs;
        if (diff < 0 || diff % 4 || diff > 4 * group[3][i]) {
          ok = false;
          break;
        }
        sumLoss += diff / 4;
      }
      if (ok && sumLoss == signLoss)
        return true;
    }
    return false;
  }
  bool finish(const Row &rem) {
    int c = order[3];
    group[c] = rem;
    int code = 0, ns = 0, nb = 0;
    for (int i = 0; i < 16; i++) {
      if (rem[i] & 1)
        code ^= vectors[i];
      (sm >> i & 1 ? ns : nb) += rem[i];
    }
    if (code != 32 || ns != slot[c][1] || nb != slot[c][0])
      return false;
    if (!moment())
      return false;
    for (int m : binCuts) {
      int n = mass(o, m);
      Four k{};
      for (int c = 0; c < 4; c++)
        k[c] = mass(group[c], m);
      if (n == 12 && *max_element(k.begin(), k.end()) > 7)
        return false;
      if (k[0] + k[1] < 4 || k[0] + k[2] < 4 || k[1] + k[3] < 4 ||
          k[2] + k[3] < 4)
        return false;
    }
    for (int m : realCuts) {
      int n = mass(x, m);
      if (n < 13 || n > 15)
        continue;
      Four k{};
      for (int c = 0; c < 4; c++)
        k[c] = mass(group[c], m);
      for (int c = 0; c < 4; c++)
        k[c] += mass(heavy[c], m);
      if (find(shapes[n].begin(), shapes[n].end(), k) == shapes[n].end())
        return false;
    }
    return true;
  }
  int go(int k, Row rem) {
    if (++nodes > limit)
      return -1;
    if (k == 3) {
      if (finish(rem)) {
        cout << "split " << tag << " " << axis << " " << id;
        for (auto &v : group)
          for (int n : v)
            cout << " " << n;
        for (auto &v : heavy)
          for (int n : v)
            cout << " " << n;
        cout << "\n";
      }
      return 0;
    }
    int c = order[k];
    for (auto &v : opt[c]) {
      bool ok = true;
      for (int i = 0; i < 16; i++)
        if (v[i] > rem[i]) {
          ok = false;
          break;
        }
      if (!ok)
        continue;
      group[c] = v;
      Row r = rem;
      for (int i = 0; i < 16; i++)
        r[i] -= v[i];
      int res = go(k + 1, r);
      if (res)
        return res;
    }
    return 0;
  }
  int run() {
    iota(order, order + 4, 0);
    sort(order, order + 4, [&](int a, int b) {
      return slot[a][1] + slot[a][0] < slot[b][1] + slot[b][0];
    });
    for (int k = 0; k < 3; k++) {
      int c = order[k];
      generate(c);
      if (opt[c].empty())
        return 0;
    }
    sort(order, order + 3,
         [&](int a, int b) { return opt[a].size() < opt[b].size(); });
    return go(0, o);
  }
};
void add(int n, int a, int b, int t) {
  shapes[n].push_back({n - a - b + t, b - t, a - t, t});
}
int main() {
  ifstream f("joint.in"), geo("geometry.in");
  int S, n;
  geo >> S >> n;
  assert(S == sm);
  for (auto &a : columns)
    for (int &v : a)
      geo >> v;
  for (int j = 0; j < n; j++) {
    int m, v;
    geo >> m;
    realCuts.push_back(m);
    if (popcount((unsigned)m) == 6) {
      binCuts.push_back(m);
      binCuts.push_back(65535 ^ m);
    }
  }
  for (int i = 0; i < 16; i++) {
    int last = (accumulate(columns[i], columns[i] + 6, 0) - 4) / 4;
    int v = 1;
    for (int j = 1; j <= 4; j++)
      v |= ((1 - columns[i][j]) / 2) << (j);
    vectors[i] = v | ((last & 1) << 5);
  }
  add(13, 9, 9, 8);
  for (auto a : vector<Four>{{8, 10, 7}, {9, 9, 8}, {9, 10, 8}, {10, 10, 9}}) {
    add(14, a[0], a[1], a[2]);
    add(14, a[1], a[0], a[2]);
  }
  for (auto a : vector<Four>{{4, 4, 3},
                             {7, 7, 6},
                             {7, 9, 6},
                             {7, 11, 6},
                             {8, 10, 7},
                             {8, 11, 7},
                             {9, 9, 6},
                             {9, 9, 7},
                             {9, 9, 8},
                             {9, 10, 7},
                             {9, 10, 8},
                             {9, 11, 8},
                             {10, 10, 7},
                             {10, 10, 8},
                             {10, 10, 9},
                             {10, 11, 9},
                             {11, 11, 10}}) {
    add(15, a[0], a[1], a[2]);
    add(15, a[1], a[0], a[2]);
  }

  int ng;
  f >> ng;
  for (int k = 0; k < ng; k++) {
    Hist h, e;
    for (auto &v : h)
      f >> v;
    for (auto &v : e)
      f >> v;
    tag = k;
    for (int phase = 0; phase < 3; phase++) {
      int axis, nr;
      f >> axis >> nr;
      for (int row = 0; row < nr; row++) {
        int id;
        Row x, o;
        array<Row, 4> heavy;
        f >> id;
        for (auto &v : x)
          f >> v;
        for (auto &v : o)
          f >> v;
        for (auto &r : heavy)
          for (auto &v : r)
            f >> v;
        Checker q(heavy, x, o, h, e, axis, id, 1000000000LL);
        int good = q.run();
        if (good != 0) {
          cerr << "Incomplete role search" << endl;
          return 2;
        }
      }
      cout << "complete " << k << " " << axis << " " << nr << endl;
    }
  }
}
