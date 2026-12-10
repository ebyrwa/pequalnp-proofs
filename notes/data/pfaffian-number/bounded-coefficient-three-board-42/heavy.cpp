#include <algorithm>
#include <array>
#include <bit>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using R = array<int, 16>;
int v[16], bs[16], s, xid;
R x, e;
int parity;
long long printed = 0;
int total(const R &a, int m) {
  int d = 0;
  for (; m; m &= m - 1)
    d += a[countr_zero((unsigned)m)];
  return d;
}
void leaf(int n) {
  R o{};
  for (int i = 0; i < 16; i++)
    o[i] = x[i] - e[i];
  int sm = total(e, s);
  if (parity)
    return;
  int tot = 41 - n;
  for (auto b : bs) {
    int sz = total(o, b);
    if (sz < 12 || tot - sz < 12 || sz % 2)
      return;
    if (b != s && total(x, b) == 13 && sz != 12)
      return;
  }
  cout << xid << " " << n << " " << sm;
  for (auto a : o)
    cout << " " << a;
  cout << "\n";
  printed++;
}
void visit(int i, int left, int n) {
  if (i == 16) {
    if (left == 0)
      leaf(n);
    return;
  }
  for (int k = 0; k <= min(x[i], left); k++) {
    e[i] = k;
    if (k % 2)
      parity ^= v[i];
    visit(i + 1, left - k, n);
    if (k % 2)
      parity ^= v[i];
  }
}
int main() {
  ifstream in("ax.in");
  int n;
  in >> n >> s;
  vector<pair<int, R>> data;
  for (int i = 0; i < n; i++) {
    in >> xid;
    for (int &j : x)
      in >> j;
    data.push_back({xid, x});
  }
  for (int &j : v)
    in >> j;
  for (int &j : bs)
    in >> j;
  for (auto p : data) {
    xid = p.first;
    x = p.second;
    parity = 0;
    for (int i = 0; i < 16; i++)
      if (x[i] % 2)
        parity ^= v[i];
    for (int n : {1, 3, 5, 7})
      visit(0, n, n);
  }
  cerr << printed << " odd margins\n";
}
