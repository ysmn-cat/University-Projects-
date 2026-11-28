#include <iostream>
#include <fstream>
#include <vector>
#include <algorithm>

using namespace std;

vector<int> DetermineSelectedItems(const vector<vector<int>>& KnapsackTable, int Capacity, int N,
                                  const vector<int>& weight, const vector<int>& value) {

    vector<int> Selected(N, 0); // Initialize all items as not selected (0)
    int RemainingCapacity = Capacity;
    
    for (int i = N; i > 0; i--) {
        if (KnapsackTable[i][RemainingCapacity] != KnapsackTable[i-1][RemainingCapacity]) {
            Selected[i-1] = 1; //array is from 0 to N-1
            RemainingCapacity -= weight[i-1];
        }
    }
    
    return Selected;
}

vector<vector<int>> Knapsack(int Capacity, int N, vector<int>& weight, vector<int>& value) {
    vector<vector<int>> KnapsackTable(N + 1, vector<int>(Capacity + 1, 0));

    // Fill the table
    for (int i = 1; i <= N; i++) {
        for (int w = 1; w <= Capacity; w++) {

            if (weight[i-1] <= w) {
                KnapsackTable[i][w] = max(
                    KnapsackTable[i-1][w],
                    KnapsackTable[i-1][w-weight[i-1]] + value[i-1]
                );
            } 
            else {
                KnapsackTable[i][w] = KnapsackTable[i-1][w];
            }
        }
    }

    // // Print the table
    // cout << "Knapsack Table Using DP: "<< endl;
    // for (int i = 0; i <= N; i++) {
    //     for (int j = 0; j <= Capacity; j++) {
    //         cout << KnapsackTable[i][j] << "\t";
    //     }
    //     cout << endl;
    // }

    return KnapsackTable;
}

int main() {
    int KnapsackCapacity, ItemsQuantity;
    vector<int> ItemsWeight, ItemsValue;

    // Reading the input file
    ifstream inputFile("input.txt");
    if (!inputFile.is_open()) {
        cerr << "Error opening file!" << endl;
        return 1; }
    inputFile >> KnapsackCapacity >> ItemsQuantity;
    for (int i = 0; i < ItemsQuantity; ++i) {
        int weight, value;
        inputFile >> weight;
        ItemsWeight.push_back(weight); }
    for (int i = 0; i < ItemsQuantity; ++i) {
        int value;
        inputFile >> value;
        ItemsValue.push_back(value); }
    inputFile.close();

    // Knapsack using DP
    auto Table = Knapsack(KnapsackCapacity, ItemsQuantity, ItemsWeight, ItemsValue);
    vector<int> selectedItems = DetermineSelectedItems(Table, KnapsackCapacity, ItemsQuantity, ItemsWeight, ItemsValue);
    
    // Writing the output file
    ofstream outputFile("DP_output.txt");
    if (!outputFile.is_open()) {
        cerr << "Error creating output file!" << endl;
        return 1; }
    outputFile << "Knapsack Results Using DP is:" << endl;
    for (int item : selectedItems) {
        outputFile << item << " "; }
    outputFile.close();

    return 0;
}