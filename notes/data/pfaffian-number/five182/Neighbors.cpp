// Enumerate the labelled orbit points sharing at least 36 opposite coefficients with P.
#include <algorithm>
#include <array>
#include <bit>
#include <bitset>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>

using namespace std;
constexpr int labels = 10, terms = 72;
struct Action { array<int,labels> image, sign; };
struct Term { array<int,4> word; int sign; };
struct Choice {
    int index;
    bitset<terms> equal_label;
    bitset<terms> negative_factor;
};
using Counts = array<array<int,labels>,labels>;
using Code = array<int,terms>;
using Placement = array<int,8>;

int main() {
    vector<Action> group(720);
    for (auto& g : group) {
        for (int& v : g.image) cin >> v;
        for (int& v : g.sign) cin >> v;
    }
    array<Term,terms> ref, moving;
    Counts lookup;
    for (auto& row : lookup) row.fill(-1);
    for (int i = 0; i < terms; ++i) {
        for (int& v : ref[i].word) cin >> v;
        cin >> ref[i].sign;
        auto& position = lookup[ref[i].word[0]][ref[i].word[1]];
        assert(position == -1);
        position = i;
    }
    assert(cin);
    map<Code,Placement> representatives;
    array<int,4> order{0,1,2,3};
    long long hits = 0;
    do {
        for (int i = 0; i < terms; ++i) {
            moving[i].sign = ref[i].sign;
            for (int j = 0; j < 4; ++j) moving[i].word[j] = ref[i].word[order[j]];
        }
        for (int a = 0; a < 720; ++a) for (int b = 0; b < 720; ++b) {
            array<Counts,2> counts{};
            vector<pair<int,int>> matched;
            for (int i = 0; i < terms; ++i) {
                const auto& t = moving[i].word;
                int target = lookup[group[a].image[t[0]]][group[b].image[t[1]]];
                if (target < 0) continue;
                matched.emplace_back(i,target);
                for (int k = 0; k < 2; ++k) ++counts[k][t[k+2]][ref[target].word[k+2]];
            }
            auto upper_bound = [](const Counts& matrix) {
                int total = 0;
                for (const auto& r : matrix) total += *max_element(r.begin(), r.end());
                return total;
            };
            if (upper_bound(counts[0]) < 36 || upper_bound(counts[1]) < 36) continue;
            array<vector<Choice>,2> choices;
            for (int k = 0; k < 2; ++k) for (int c = 0; c < 720; ++c) {
                int possible = 0;
                for (int i = 0; i < labels; ++i) possible += counts[k][i][group[c].image[i]];
                if (possible < 36) continue;
                Choice opt{c,{},{}};
                for (auto [i,h] : matched) {
                    const auto& t = moving[i].word;
                    if (group[c].image[t[k+2]] != ref[h].word[k+2]) continue;
                    opt.equal_label.set(i);
                    int sign = group[c].sign[t[k+2]];
                    if (k == 0) sign *= moving[i].sign * ref[h].sign * group[a].sign[t[0]] * group[b].sign[t[1]];
                    if (sign < 0) opt.negative_factor.set(i);
                }
                choices[k].push_back(opt);
            }
            for (const auto& u : choices[0]) for (const auto& v : choices[1]) {
                auto common = u.equal_label & v.equal_label;
                auto opposite = common & (u.negative_factor ^ v.negative_factor);
                if (opposite.count() < 36) continue;
                assert(common.count() == 36 && opposite.count() == 36);
                ++hits;
                array<int,4> ids{a,b,u.index,v.index};
                Code code{};
                for (int i = 0; i < terms; ++i) {
                    int word = 0, sign = moving[i].sign;
                    for (int j = 0; j < 4; ++j) {
                        int x = moving[i].word[j];
                        word = word*10 + group[ids[j]].image[x];
                        sign *= group[ids[j]].sign[x];
                    }
                    code[i] = 2*word + int(sign < 0);
                }
                sort(code.begin(), code.end());
                representatives.try_emplace(code, Placement{order[0],order[1],order[2],order[3],a,b,u.index,v.index});
            }
        }
    } while (next_permutation(order.begin(), order.end()));
    assert(hits == 16384 && representatives.size() == 64);
    ofstream output("neighbors.txt");
    for (const auto& [code,placement] : representatives) {
        for (int q : placement) output << q << ' ';
        for (int q : code) output << q << ' ';
        output << '\n';
    }
    assert(output);
    cout << hits << " placements give " << representatives.size() << " distinct signed neighbors.\n";
}
