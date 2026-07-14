#include <iostream>
#include <string>

using namespace std;

int main()  {

    string first_name, last_name;
    int age;
    double height;

    while (true)    {
        cout << "Enter your first name: " << endl;
        getline(cin, first_name);
        if (first_name != "")
            break;
        cout << "Please enter a valid first name."<< endl;
    }

    while (true) {
        cout << "Enter your last name: " << endl;
        getline(cin, last_name);
        if (last_name != "")
            break;
        cout << "Please enter a valid last name." << endl;
    }

    while (true)    {
        cout << "Enter your age: " << endl;
        cin >> age;
        if (age <= 18) {
            cout << "You are too young to proceed." << endl;
            break;
        }
        else if (age >= 50) {
            cout << "You are above the age limit to proceed." << endl;
            continue;
        }
        break;
    }

    while (true)    {
        cout << "Enter your height: " << endl;
        cin >> height;
        if (height < 1.4){
            cout << "You are too short to proceed: " << endl;
            break;
        }
        else if (height > 2)    {
            cout << "You are too tall to proceed: " << endl;
            break;
        }
        else {
            break;
        }

    }


    return 0;
}