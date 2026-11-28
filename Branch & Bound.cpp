#include <iostream>
#include <fstream>
#include <vector>
#include <algorithm>
#include <queue>
#include <functional>
using namespace std;

// the code doesn't give out a full answer, and i haven't found out why

class Node {
public:
    int level;
    int weight;
    int value;
    int bound;
    vector<bool> path;

    Node(int l, int w, int p, int b, vector<bool> pth) 
        : level(l), weight(w), value(p), bound(b), path(pth) {}

    bool operator<(const Node& other) const {
        return bound < other.bound;
    }
};

class KnapsackBB {
    int capacity;
    int nItems;
    vector<int> weights;
    vector<int> values;
    int bestProfit;
    vector<bool> bestSolution;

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

public:
    KnapsackBB(int cap, int n, const vector<int>& w, const vector<int>& p) 
        : capacity(cap), weights(w), values(p), nItems(n), bestProfit(0) {}

    void breadthFirstBB() {
        queue<Node> Q;
        Node root(0, 0, 0, calculateBound(0,0,0), {});
        Q.push(root);
        bestProfit = root.value; 

        while (!Q.empty()) {
            Node v = Q.front(); 
            Q.pop();

            if (v.level == nItems) {
                    if (v.value > bestProfit) {
                        bestProfit = v.value;
                        bestSolution = v.path;
                    }
                    continue;
                }

            if (v.bound > bestProfit) {
                // Include next item
                int newWeight = v.weight + weights[v.level];
                int newProfit = v.value + values[v.level];
                vector<bool> includePath = v.path; 
                includePath.push_back(true);
                if (newWeight <= capacity) {
                    double includeBound = calculateBound(v.level+1, newWeight, newProfit);
                    Q.push(Node(v.level+1, newWeight, newProfit, includeBound, includePath));
                }

                // Exclude next item
                vector<bool> excludePath = v.path; 
                excludePath.push_back(false);
                double excludeBound = calculateBound(v.level+1, v.weight, v.value);
                if (excludeBound > bestProfit)
                    Q.push(Node(v.level+1, v.weight, v.value, excludeBound, excludePath));
            }    
        }

        while (bestSolution.size() < nItems) {
            bestSolution.push_back(false);
        }
    }


    void bestFirstBB() {
        priority_queue<Node> PQ;
        Node root(0, 0, 0, calculateBound(0, 0, 0), {});
        PQ.push(root);
        bestProfit = root.value;

        while (!PQ.empty()) {
            Node v = PQ.top();
            PQ.pop();

            if (v.level == nItems) {
                if (v.value > bestProfit) {
                    bestProfit = v.value;
                    bestSolution = v.path;
                }
                continue;
            }


            if (v.bound > bestProfit) {
                // Include next item
                vector<bool> includePath = v.path;
                includePath.push_back(true);
                int newWeight = v.weight + weights[v.level];
                int newProfit = v.value + values[v.level];
                
                if (newWeight <= capacity) {
                    if (newProfit > bestProfit) {
                        bestProfit = newProfit;
                        bestSolution = includePath;
                    }
                    double includeBound = calculateBound(v.level + 1, newWeight, newProfit);
                    PQ.push(Node(v.level+1, newWeight, newProfit, includeBound, includePath));
                }

                // Exclude next item
                vector<bool> excludePath = v.path;
                excludePath.push_back(false);
                int excludeBound = calculateBound(v.level+1, v.weight, v.value);
                if (excludeBound > bestProfit) {
                    PQ.push(Node(v.level+1, v.weight, v.value, excludeBound, excludePath));
                }
            }
        }

        while (bestSolution.size() < nItems) {
            bestSolution.push_back(false);
        }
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

    KnapsackBB kt_bf(KnapsackCapacity, itemsQuantity, itemsWeight, itemsValue);
    kt_bf.breadthFirstBB();

    KnapsackBB kt_bestf(KnapsackCapacity, itemsQuantity, itemsWeight, itemsValue);
    kt_bestf.bestFirstBB();

    ofstream outputFile("BB_output.txt");
    if (!outputFile.is_open()) {
        cerr << "Error creating output file!" << endl;
        return 1;
    }

    outputFile << "Sorted Items (by Value/Weight ratio):\n";
    outputFile << "Index\tWeight\tValue\tRatio\n";
    for (int i = 0; i < itemsQuantity; ++i) {
        double ratio = (double)itemsValue[i] / itemsWeight[i];
        outputFile << i << "\t" << itemsWeight[i] << "\t" 
             << itemsValue[i] << "\t" << ratio << endl; 
    }
    outputFile << endl;
    
    outputFile << "Knapsack Results Using Breadth-First Branch and Bound:\n";
    outputFile << "Total Profit: " << kt_bf.getBestProfit() << endl;
    outputFile << "Solution Vector: ";
    vector<bool> solution_bf = kt_bf.getBestSolution();
    for (bool included : solution_bf) {
        outputFile << (included ? "1 " : "0 ");
    }
    outputFile << endl << endl;
    
    outputFile << "Knapsack Results Using Best-First Branch and Bound:\n";
    outputFile << "Total Profit: " << kt_bestf.getBestProfit() << endl;
    outputFile << "Solution Vector: ";
    vector<bool> solution_bestf = kt_bestf.getBestSolution();
    for (bool included : solution_bestf) {
        outputFile << (included ? "1 " : "0 ");
    }
    outputFile << endl;
    
    outputFile.close();

    return 0;
}






