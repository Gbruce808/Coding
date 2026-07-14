#include <iostream>
#include <string>
using namespace std;


string FirstName;
string LastName;

string get_fName(string& FirstName) {
    cout << "Enter your first name: " << endl;
    cin >> FirstName;
    return FirstName;
}

string get_lName(string& LastName) {
    cout << "Enter your last name: " << endl;
    cin >> LastName;
    return LastName;
}

int main() {
    get_fName(FirstName);
    get_lName(LastName);
    cout << "Hello, " << FirstName << " " << LastName << "!" << endl;
    return 0;
}