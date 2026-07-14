#include <iostream>
#include <cmath>
using namespace std;

int numArray[5];

// Getting a singular number from user input returning its value

int get_num(int index)
{
    int num;
    cout << "Enter value for number " << index + 1 << ": ";
        cin >> num;        
        return num;
}

int main() 
{
    for(int i = 0; i < 5; i++)
        numArray[i] = get_num(i);

    cout << "\nYou entered: \n";
    for (int i = 0; i < 5; i++)
        cout << "numArray [" << i << "]: " << numArray[i] << endl;
    return 0;
}