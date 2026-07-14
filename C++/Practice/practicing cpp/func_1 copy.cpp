#include <iostream>
#include <string>

using namespace std;

string greeting(string name) {                                 
    return "Hello, welcome to my first application, " + name;
}


string get_name() {
    string name;
    cout << "Please enter your first name: " << endl;
    cin >> name;
    return name;
}

void countdown() {
    for (int n = 5; n > 0; n--) {
        cout << n << " ";
    }
}

string lift_off()   {
    return "We've got LIFT OFF!" ;

}



int main() {

    string name;
    string lift;

    name = get_name();
    lift = lift_off();
    
    cout << greeting(name) << endl << endl;
    countdown();
    cout  << endl << endl;
    
    
    cout << lift << endl;


    return 0;

}