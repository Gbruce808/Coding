#include <iostream>

using namespace std;


// functions

// [string - stating that the value being returned is a string datatype]
// [greeting - naming this function greeting]
// [string name - setting a parameter for name passed by the get_name function]
string greeting(string name) {                                 

// [return the following when this function is called... and add the value returned by the get_name function (name)]
    return "Hello, welcome to my first application, " + name;
}


// creating the function named - get_name, not sure why there are no parameters
string get_name() {
    
    // [initializing the variable called name which will be used in the greeting]
    string name;

    // Prompting the user for their name in the console
    cout << "Please enter your first name: " << endl;

    // assigning the value the user entered into the name variable
    cin >> name;

    // returning the value held in name for when the function is called
    return name;
}

void countdown() {

    for (int n = 5; n > 0; n--) {
        cout << n << endl;
    }
}

string lift_off(string lift)   {

    cout << "We've got LIFT OFF!" << endl;
    cin >> lift;
    return lift;



}



// the main function is what will run and call the other functions
int main() {

    // Now initializing the variable called name local to the main function and assigning it the value passed by the get_name function
    string name = get_name();
    string lift;

    // using the var name local to the main funciton as a parameter to the function greeting
    cout << greeting(name) << endl << endl;
    countdown();
    cout  << endl;
    

    lift = lift_off(lift);
    cout << lift << endl;





    return 0;

    



}