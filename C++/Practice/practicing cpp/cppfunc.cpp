#include <iostream>
#include <string>
using namespace std;

string get_fName() {
    string fName;
    cout << "Enter your first name: " << endl;
    cin >> fName;
    return fName;
}

string get_lName() {
    string lName;
    cout << "Enter your last name: " << endl;
    cin >> lName;
    return lName;
}

int main() {
    string firstname = get_fName();
    string lastname  = get_lName();

    cout << "Hello, " << firstname << " " << lastname << "!" << endl;
    return 0;
}
