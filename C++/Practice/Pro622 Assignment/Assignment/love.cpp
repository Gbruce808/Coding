#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

int main() 
{

    vector<int> data = {
    0b1001001 ^ 3,
    0b0100000 ^ 3,
    0b1101100 ^ 3,
    0b1101111 ^ 3,
    0b1110110 ^ 3,
    0b1100101 ^ 3,
    0b0100000 ^ 3,
    0b1111001 ^ 3,
    0b1101111 ^ 3,
    0b1110101 ^ 3
};

    reverse(data.begin(), data.end());

    string result = "";

    for (auto &x : data) {
        result += char((x ^ 3));
    }

    reverse(result.begin(), result.end());

    // You always say debugging is like solving a mystery… solve this one ❤️

    cout << result << endl;

    return 0;
}