#include <iostream>

using namespace std;


int main()  {

    string first_name;
    string last_name;
    int age;
    double height;

    cout << "Enter your First name: ";
    cin >> first_name;

    cout << "Enter you Last name: ";
    cin >> last_name;

    cout << "Enter you age: ";
    cin >> age;

    cout << "Enter your height: ";
    cin >> height;

    cout << "Name: " << first_name + ' ' + last_name << endl;
    cout << "Age: " << age << endl;
    cout << "Height: " << height << endl;

    return 0;



}