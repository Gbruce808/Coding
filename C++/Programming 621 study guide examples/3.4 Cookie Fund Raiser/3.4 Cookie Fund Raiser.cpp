#include <iostream>
#include <string>
#include <iomanip>

using namespace std;

int main()
{
//  Declare the variables used in this program
    string name;
    int numOfVolunteers;
    int numOfBoxesSold;
    int totalNumOfBoxesSold;
    int counter;
    double costOfOneBox;

//  Prompt the user to enter the number of student volunteers
    cout << fixed << showpoint << setprecision (2);
    cout << "Enter the number of volunteers: ";

//  Inputs number of volunteers into the variable numOfVolunteers
    cin >> numOfVolunteers;
    cout << endl;

//  Initializes the variables totalNumOfBoxesSold and the counter variable
    totalNumOfBoxesSold = 0;
    counter = 0;

//  Check the value of counter to determine how many students’ data have been read.
//  If the counter is less than numOfVolunteers, the while loop proceeds for the next iteration. 
    while (counter < numOfVolunteers)
    {
//  Prompt the user to input the student’s name and the number of boxes sold by the student.        
        cout << "Enter the volunteer's name and the number of boxes sold: ";

//  Inputs the student’s name into the variable name and the number of boxes sold by the student into the variable numOfBoxesSold.         
        cin >> name >> numOfBoxesSold;
        cout << endl;

//  Update the value of totalNumOfBoxesSold by adding the value of numOfBoxesSold to its current value
        totalNumOfBoxesSold = totalNumOfBoxesSold + numOfBoxesSold;

//  Increment the value of counter by 1        
        counter++;
    }

//  Output the total number of boxes sold
    cout << "The total number of boxes sold: " << totalNumOfBoxesSold << endl;

//  Prompt the user to input the cost of one box of cookies    
    cout << "Enter the cost of one box: ";

//  Input the cost in the variable costOfOneBox
    cin >> costOfOneBox;
    cout << endl;

//  Output the total money made by selling cookies
    cout << "The total money made by selling cookies: $" << totalNumOfBoxesSold * costOfOneBox << endl;

//  Output the average number of boxes sold by each volunteer.     
    if (counter != 0)
        cout << "The average number of boxes sold by each volunteer: " << totalNumOfBoxesSold / counter << endl;
    else
        cout << "No input" << endl;

    return 0;


}