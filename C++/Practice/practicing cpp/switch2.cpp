#include <iostream>

using namespace std;

int main()  {

    int num;

    cout << "Choose a number from 1 - 10: ";
    cin >> num;

    switch(num) {
        case 1: cout << "odd"; break;
        case 2: cout << "even"; break;
        case 3: cout << "odd ";
        case 4: cout << "4 is even"; break;
        case 5: cout << "half way through, odd"; break;
        case 6: cout << "even ";
        case 7: cout << "7 is odd"; break;
        case 8: cout << "even"; break;
        case 9: cout << "almost there, odd "; 
        case 10: cout << "even"; break;
        default: cout << "value outside of range.";break;

    }

    return 0;
}