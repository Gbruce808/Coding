#include <iostream>
using namespace std;

int main() {

    int rows = 5;

    // Rows
    for (int i = 1; i <= rows; i++) {
        // Print spaces
        for (int s = 1; s <= rows - i; s++) {
            cout << " ";
        }
        // Print stars
        for (int j = 1; j <= 2 * i - 1; j++) {
            cout << "*";
        }
        cout << endl;
    }

}