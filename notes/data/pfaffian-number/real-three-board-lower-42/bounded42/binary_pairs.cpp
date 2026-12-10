#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <unordered_set>
#include <vector>
using namespace std;
using U = uint64_t;
using Row = array<int, 16>;
using Role = array<Row, 2>;
constexpr int S = 33047;
U T[16][16];
using Key = pair<vector<int>, vector<int>>;
map<Key, vector<U>> memo;
const vector<U> &patterns(vector<int> a, vector<int> b) {
  auto key = make_pair(a, b);
  auto it = memo.find(key);
  if (it != memo.end())
    return it->second;
  assert(a.size() == b.size());
  auto &out = memo[key];
  do {
    U r = 0;
    for (int i = 0; i < int(a.size()); i++)
      r ^= T[a[i]][b[i]];
    out.push_back(r);
  } while (next_permutation(b.begin(), b.end()));
  sort(out.begin(), out.end());
  out.erase(unique(out.begin(), out.end()), out.end());
  return out;
}
bool ok(const Role &a, const Role &b) {
  vector<const vector<U> *> opts;
  for (int i = 0; i < 2; i++)
    for (int j = 0; j < 2; j++) {
      vector<int> l, r;
      for (int h = 0; h < 16; h++) {
        if ((S >> h & 1) == i)
          for (int n = 0; n < a[j][h]; n++)
            l.push_back(h);
        if ((S >> h & 1) == j)
          for (int n = 0; n < b[i][h]; n++)
            r.push_back(h);
      }
      opts.push_back(&patterns(l, r));
    }
  sort(opts.begin(), opts.end(),
       [](auto a, auto b) { return a->size() < b->size(); });
  for (auto a : *opts[0])
    for (auto b : *opts[1])
      for (auto c : *opts[2])
        if (binary_search(opts[3]->begin(), opts[3]->end(),
                          (1ull << 35) ^ a ^ b ^ c))
          return true;
  return false;
}
int main() {
  int V[16];
  ifstream g("vectors.in");
  int n;
  for (int &i : V)
    g >> i;
  for (int i = 0; i < 16; i++)
    for (int j = 0; j < 16; j++)
      for (int h = 0; h < 6; h++)
        if (V[i] >> h & 1)
          T[i][j] |= U(V[j]) << (6 * h);
  ifstream f("roles.in");
  f >> n;
  vector<Role> role(n);
  for (auto &q : role)
    for (auto &v : q)
      for (int &i : v)
        f >> i;
  f >> n;
  for (int i = 0; i < n; i++) {
    int a, b;
    f >> a >> b;
    if (ok(role[a], role[b]))
      cout << a << " " << b << "\n";
  }
}
