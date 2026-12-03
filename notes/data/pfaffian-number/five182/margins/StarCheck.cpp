// Independent check of four incident marginal signatures at a common axis.
#include <array>
#include <iostream>
#include <vector>

struct Signature {
    int covered;
    int even;
    int odd;
};

bool allowed(const std::array<Signature, 4>& star) {
    for (int i = 0; i < 4; ++i) {
        int common_even = 511;
        int common_odd = 511;
        for (int j = 0; j < 4; ++j) {
            if (j == i) continue;
            common_even &= star[j].even;
            common_odd &= star[j].odd;
        }
        if (star[i].covered & ~(common_even | common_odd)) return false;
    }
    return true;
}

int main() {
    int n;
    if (!(std::cin >> n)) return 1;
    std::vector<Signature> profiles(n);
    for (auto& v : profiles) std::cin >> v.covered >> v.even >> v.odd;
    if (!std::cin) return 1;
    std::vector<bool> seen(n);
    for (int a = 0; a < n; ++a)
        for (int b = a; b < n; ++b)
            for (int c = b; c < n; ++c)
                for (int d = c; d < n; ++d)
                    if (allowed({profiles[a], profiles[b], profiles[c], profiles[d]}))
                        seen[a] = seen[b] = seen[c] = seen[d] = true;
    for (int i = 0; i < n; ++i)
        if (seen[i]) std::cout << i << '\n';
}

