#include <iostream>
using namespace std;

// A funciton that returns a value inputted by the user when called
int getNum1() {

    int num1;

    cout << "Enter a number: " << endl;
    cin >> num1;
    return num1;

}

// Another funciton that returns a value inputted by the user when called
int getNum2() {

    int num2;

    cout << "Enter a number: " << endl;
    cin >> num2;
    return num2;

}

// A function that adds exactly 2 numbers, it requires 2 parameters to work, a and b. It returns the value of the sum of the values entered into those parameter becoming arguments
int addNums(int a, int b) {

    return a + b;

}

// The main function will call the functions in order as defined. executing their actions procedurally.
int main() {

    // creating a local variable inside the main function to store the data returned by functions 
    int num1 = getNum1();
    int num2 = getNum2();

    // calling function to add the values stored in the local variables
    int number = addNums(num1, num2); 

    // Displaying result 
    cout << "The sum of the numbers you have entered is: " << number << endl;

    return 0;
}