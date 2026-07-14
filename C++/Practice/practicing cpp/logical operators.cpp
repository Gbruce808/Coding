#include <iostream>
using namespace std;

int main()  {

    bool check_age;
    bool check_weight;

    cout << "Are you older than 18? y/n: "<< endl;
    cin >> check_age;
    if (check_age == 'y'){
        cout << "You are old enough" << endl;
        check_age = true;
        
    } 
    else if (check_age == 'n') {
        cout << "You are not old enough" << endl;
        check_age = false;
    }



}