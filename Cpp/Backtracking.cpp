#include <iostream>
#include <fstream>
#include <vector>
#include <algorithm>
#include <queue>
using namespace std;

class Node {
public:
    int level;
    int weight;
    int value;
    int bound;
    Node* left;
    Node* right;
    vector<bool> path; // Track path to this node

    Node(int l, int w, int p, int b, vector<bool> pth) 
        : level(l), weight(w), value(p), bound(b), left(nullptr), right(nullptr), path(pth) {}
};

class KnapsackTree {
    Node* root;
    int capacity;
    int nItems;
    vector<int> weights;
    vector<int> values;
    int bestProfit;
    vector<bool> bestSolution; // Track best solution path

    double calculateBound(int level, int weight, int profit) {
        double bound = profit;
        int remaining_capacity = capacity - weight;

        for (int i = level+1; i < nItems; ++i) {
            if (weights[i] <= remaining_capacity) {
                bound += values[i];
                remaining_capacity -= weights[i];
            } else {
                bound += values[i] * ((double)remaining_capacity / weights[i]);
                break;
            }
        }
        return bound;
    }

    void buildTree(Node* parent, bool include) {
        int currentLevel = abs(parent->level) + 1;
        if (currentLevel > nItems) {
            return;
        }

        vector<bool> newPath = parent->path;
        newPath.push_back(include);

        if (include) {
            int newWeight = parent->weight + weights[currentLevel-1];
            
            if (newWeight <= capacity) {
                int newProfit = parent->value + values[currentLevel-1];
                double bound = calculateBound(currentLevel, newWeight, newProfit);
                
                if (bound > bestProfit) {
                    parent->right = new Node(currentLevel, newWeight, newProfit, bound, newPath);
                    
                    if (currentLevel == nItems && newProfit > bestProfit) {
                        bestProfit = newProfit;
                        bestSolution = newPath;
                    }
                    
                    buildTree(parent->right, true);
                    buildTree(parent->right, false);
                }
            }

        } else {
            
            double bound = calculateBound(currentLevel, parent->weight, parent->value);
            
            if (bound > bestProfit) {
                parent->left = new Node(currentLevel, parent->weight, parent->value, bound, newPath);
                
                if (currentLevel == nItems && parent->value > bestProfit) {
                    bestProfit = parent->value;
                    bestSolution = newPath;
                }
                
                buildTree(parent->left, true);
                buildTree(parent->left, false);
            }
        }
    }

public:
    KnapsackTree(int cap, int n, const vector<int>& w, const vector<int>& p) 
        : capacity(cap), weights(w), values(p), nItems(n), root(nullptr), bestProfit(0) {}

    void build() {
        root = new Node(0, 0, 0, calculateBound(0, 0, 0), {});
        buildTree(root, true);
        buildTree(root, false);
    }

    int getBestProfit() const {
        return bestProfit;
    }

    vector<bool> getBestSolution() const {
        return bestSolution;
    }
};

int main() {
    int KnapsackCapacity, itemsQuantity;
    vector<int> itemsWeight, itemsValue;
    ifstream inputFile("input.txt");
    if (!inputFile.is_open()) {
        cerr << "Error opening file!" << endl;
        return 1; 
    }
    inputFile >> KnapsackCapacity >> itemsQuantity;
    for (int i = 0; i < itemsQuantity; ++i) {
        int weight;
        inputFile >> weight;
        itemsWeight.push_back(weight); 
    }
    for (int i = 0; i < itemsQuantity; ++i) {
        int value;
        inputFile >> value;
        itemsValue.push_back(value); 
    }
    inputFile.close();
    
    // Sort items by value/weight ratio
    vector<int> itemIndices(itemsQuantity);
    for (int i = 0; i < itemsQuantity; ++i) {
        itemIndices[i] = i; 
    }
    sort(itemIndices.begin(), itemIndices.end(), [&](int a, int b) {
        double ratioA = (double)itemsValue[a] / itemsWeight[a];
        double ratioB = (double)itemsValue[b] / itemsWeight[b];
        return ratioA > ratioB; 
    });
    
    // Create sorted vectors
    vector<int> sortedWeights, sortedValues;
    for (int i = 0; i < itemsQuantity; ++i) {
        int originalIndex = itemIndices[i];
        sortedWeights.push_back(itemsWeight[originalIndex]);
        sortedValues.push_back(itemsValue[originalIndex]); 
    }
    itemsWeight = sortedWeights;
    itemsValue = sortedValues;

    // Create and build the knapsack tree
    KnapsackTree kt(KnapsackCapacity, itemsQuantity, itemsWeight, itemsValue);
    kt.build();

    // Get the best solution
    vector<bool> solution = kt.getBestSolution();
    
    // Write to output file
    ofstream outputFile("BT_output.txt");
    if (!outputFile.is_open()) {
        cerr << "Error creating output file!" << endl;
        return 1;
    }

    outputFile << "Sorted Items (by Value/Weight ratio):\n";
    outputFile << "Index\tWeight\tValue\tRatio\n";
    for (int i = 0; i < itemsQuantity; ++i) {
        double ratio = (double)itemsValue[i] / itemsWeight[i];
        outputFile << i << "\t" << itemsWeight[i] << "\t" 
             << itemsValue[i] << "\t" << ratio << endl; }
    outputFile << endl;
    
    outputFile << "Knapsack Results Using Backtracking is:" << endl;
    outputFile << "Total Profit: " << kt.getBestProfit() << endl;
    outputFile << "Solution Vector: ";
    for (bool included : solution) {
        outputFile << (included ? "1 " : "0 ");
    }
    outputFile << endl;
    outputFile.close();

    return 0;
}