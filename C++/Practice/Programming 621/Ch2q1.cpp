//Write a C++ statement that multiplies the value of num1 by 2, 
//adds the value of num2 to it, and then stores the result in newNum. 
//Then, write a C++ statement that outputs the value of newNum.

#include <iostream>
using namespace std;

int main()  {

    double Num1;
    double Num2;
    double newNum;


    //Input

    cout << "Enter a number for Num1: " << endl;
    cin >> Num1;
    cout << "Enter a number for Num2: " << endl;
    cin >> Num2;

    // Processing
    newNum = (Num1 * 2) + Num2;


    // Output
    cout << "This is the result: " << newNum << endl; 

    return 0;

}