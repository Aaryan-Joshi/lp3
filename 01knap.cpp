#include <iostream>
#include <vector>
using namespace std;

// Pure recursive solution (not actual branch and bound)
int knap(int val[], int weight[], int n, int W) {
    if (W == 0 || n == 0)
        return 0;

    if (weight[n-1] <= W) {
        int ans1 = val[n-1] + knap(val, weight, n-1, W - weight[n-1]);
        int ans2 = knap(val, weight, n-1, W);
        return max(ans1, ans2);
    } else {
        return knap(val, weight, n-1, W);
    }
}

// DP with memoization
int knapMemo(int val[], int wt[], int n, int W, vector<vector<int>> &dp) {
    if (n == 0 || W == 0)
        return 0;

    if (dp[n][W] != -1)
        return dp[n][W];

        if (wt[n-1] <= W) {
        int take = val[n-1] + knapMemo(val, wt, n-1, W - wt[n-1], dp);
        int notTake = knapMemo(val, wt, n-1, W, dp);
        dp[n][W] = max(take, notTake);
    } else {
        dp[n][W] = knapMemo(val, wt, n-1, W, dp);
    }

    return dp[n][W];
}

int main() {
    int val[] = {15, 14, 10, 45, 30};
    int wt[] = {2, 5, 1, 3, 4};
    int W = 7;
    int n = sizeof(val) / sizeof(val[0]);
    
    vector<vector<int>> dp(n + 1, vector<int>(W + 1, -1));

    cout << "Recursive (Brute Force): " << knap(val, wt, n, W);
    cout << "\nDP with Memoization: " << knapMemo(val, wt, n, W, dp);
    cout << endl;

    return 0;
}
