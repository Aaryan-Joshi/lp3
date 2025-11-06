#include <iostream>
using namespace std;

// Structure for an item
struct Item {
    int value, weight;
    double ratio; // store value/weight ratio
};

int main() {
    int n;
    cout << "Enter number of items: ";
    cin >> n;

    Item arr[n];

    for (int i = 0; i < n; i++) {
        cout << "Enter value and weight of item " << i + 1 << ": ";
        cin >> arr[i].value >> arr[i].weight;
        arr[i].ratio = (double)arr[i].value / arr[i].weight;
    }

    int W;
    cout << "Enter capacity of knapsack: ";
    cin >> W;

    // Simple sort by ratio in descending order
    for (int i = 0; i < n - 1; i++) {
        for (int j = i + 1; j < n; j++) {
            if (arr[i].ratio < arr[j].ratio) {
                swap(arr[i], arr[j]);
            }
        }
    }

    double totalValue = 0.0;

    for (int i = 0; i < n; i++) {
        if (arr[i].weight <= W) {
            totalValue += arr[i].value;
            W -= arr[i].weight;
        } else {
            totalValue += arr[i].value * ((double)W / arr[i].weight);
            break;
        }
    }

    cout << "\nMaximum value in knapsack = " << totalValue << endl;

    return 0;
}
