#include <iostream>
using namespace std;


int num = 10;

void change(int &num){
    cout << "Current number is: " << num << endl << endl;
    cout << "Pick a new number: ";
    cin >> num;
    cout << "New number is: " << num << endl;

}


int main() {

    change(num);

    return 0;
}