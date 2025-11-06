#include <iostream>
#include <algorithm>  // ✅ for sort() and max()
using namespace std;

struct Job {
    int id;
    int dead;
    int profit;
};

bool comp(const Job &a, const Job &b) {
    return a.profit > b.profit;
}

pair<int, int> JobScheduling(Job arr[], int n) {
    sort(arr, arr + n, comp);

    int maxi = 0;
    for (int i = 0; i < n; ++i)
        maxi = max(maxi, arr[i].dead);

    int slots[100];
    fill(slots, slots + 100, -1);

    int cnt = 0, tot_profit = 0;

    for (int i = 0; i < n; ++i) {
        for (int j = arr[i].dead; j > 0; --j) {
            if (slots[j] == -1) {
                slots[j] = arr[i].id;
                cnt++;
                tot_profit += arr[i].profit;
                break;
            }
        }
    }

    return {cnt, tot_profit};
}

int main() {
    int n;
    cout << "Enter number of jobs: ";
    cin >> n;

    Job arr[100];
    cout << "Enter id, deadline, profit for each job:\n";
    for (int i = 0; i < n; ++i)
        cin >> arr[i].id >> arr[i].dead >> arr[i].profit;

    pair<int, int> ans = JobScheduling(arr, n);
    cout << "\nMaximum jobs done: " << ans.first;
    cout << "\nTotal profit: " << ans.second << endl;

    return 0;
}

