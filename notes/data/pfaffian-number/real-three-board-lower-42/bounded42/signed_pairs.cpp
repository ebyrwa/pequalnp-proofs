#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using Row = array<int, 16>;
using Role = array<Row, 2>;
using Vec = array<int, 6>;
using Mat = array<int8_t, 36>;
int S = 33047;
Vec T[16];
const vector<Mat> &settings(vector<int> a, vector<int> b, const Row &oddr,
                            const Row &oddc, int kind) {
  using Key = tuple<vector<int>, vector<int>, Row, Row, int>;
  static map<Key, vector<Mat>> memo;
  auto key = make_tuple(a, b, oddr, oddc, kind);
  auto it = memo.find(key);
  if (it != memo.end())
    return it->second;
  assert(a.size() == b.size());
  set<Mat> distinct;
  do {
    for (int s = 0; s < 1 << (int)a.size(); s++) {
      Mat m{};
      for (int j = 0; j < (int)a.size(); j++) {
        int sign = s >> j & 1 ? 1 : -1;
        for (int i = 0; i < 6; i++)
          for (int k = 0; k < 6; k++)
            m[6 * i + k] += sign * T[a[j]][i] * T[b[j]][k];
      }
      bool ok = true;
      if (kind == 1 || kind == 2) {
        for (int i = 0; i < 6; i++) {
          int z = 18;
          for (int j = 0; j < 6; j++)
            z -= kind == 1 ? m[i + 6 * j] : m[6 * i + j];
          int odd = kind == 1 ? oddc[i] : oddr[i];
          if (z < 4 * odd || (z - 4 * odd) % 8) {
            ok = false;
            break;
          }
        }
      }
      if (ok)
        distinct.insert(m);
    }
  } while (next_permutation(b.begin(), b.end()));
  auto &v = memo[key];
  v.assign(distinct.begin(), distinct.end());
  return v;
}
bool fits(const Mat &m, const Row &r, const Row &c) {
  int hs[6], ht[6];
  int cap[6][6];
  for (int i = 0; i < 6; i++) {
    int sum = 0, sum2 = 0;
    for (int j = 0; j < 6; j++) {
      sum += m[6 * i + j];
      sum2 += m[6 * j + i];
      cap[i][j] = m[6 * i + j] / 2;
    }
    hs[i] = (sum - r[i]) / 2;
    ht[i] = (sum2 - c[i]) / 2;
  }
  for (int U = 1; U < 64; U++) {
    int demand = 0, lim = 0;
    for (int i = 0; i < 6; i++)
      if (U >> i & 1)
        demand += hs[i];
    if (!demand)
      continue;
    for (int j = 0; j < 6; j++) {
      int a = 0;
      for (int i = 0; i < 6; i++)
        if (U >> i & 1)
          a += cap[i][j];
      lim += min(ht[j], a);
    }
    if (lim < demand)
      return false;
  }
  return true;
}
bool ok(const Role &a, const Role &b) {
  Row ro{}, co{};
  for (int id = 0; id < 16; id++)
    if (S >> id & 1)
      for (int i = 0; i < 6; i++)
        if (T[id][i]) {
          ro[i] = a[1][id];
          co[i] = b[1][id];
        }
  vector<const vector<Mat> *> opts;
  int idx = 0;
  for (auto [i, j] : vector<pair<int, int>>{{0, 0}, {1, 0}, {0, 1}}) {
    vector<int> l, r;
    for (int k = 0; k < 16; k++) {
      if ((S >> k & 1) == i)
        for (int u = 0; u < a[j][k]; u++)
          l.push_back(k);
      if ((S >> k & 1) == j)
        for (int u = 0; u < b[i][k]; u++)
          r.push_back(k);
    }
    opts.push_back(
        &settings(l, r, idx == 2 ? ro : Row{}, idx == 1 ? co : Row{}, idx));
    idx++;
  }
  for (const auto &sb : *opts[1])
    for (const auto &bs : *opts[2]) {
      Mat d;
      for (int t = 0; t < 36; t++)
        d[t] = 3 - sb[t] - bs[t];
      for (const auto &bb : *opts[0]) {
        Mat z;
        bool yes = true;
        for (int t = 0; t < 36; t++) {
          int v = d[t] - bb[t];
          if (v < 0 || v % 4) {
            yes = false;
            break;
          }
          z[t] = v / 4;
        }
        if (yes && fits(z, ro, co))
          return true;
      }
    }
  return false;
}
int main() {
  int x;
  ifstream g("geometry.in");
  g >> S >> x;
  for (int i = 0; i < 16; i++) {
    Vec v{};
    int sum = 0;
    for (int &z : v) {
      g >> z;
      sum += z;
    }
    for (int j = 0; j < 6; j++)
      T[i][j] = (S >> i & 1) ? (v[j] * (sum > 0 ? 1 : -1) < 0 ? 2 : 0) : -v[j];
  }
  ifstream f("sroles.in");
  int n, k, a, b;
  f >> n;
  vector<Role> rows(n);
  for (auto &r : rows)
    for (auto &v : r)
      for (int &i : v)
        f >> i;
  f >> n;
  while (f >> k >> a >> b)
    if (ok(rows[a], rows[b]))
      cout << k << " " << a << " " << b << '\n';
}
