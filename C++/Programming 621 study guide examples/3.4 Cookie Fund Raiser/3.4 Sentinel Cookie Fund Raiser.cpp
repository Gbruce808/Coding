#include <iostream>
#include <string>
#include <iomanip>

using namespace std;

const string SENTINEL = "-1";

int main()
{
//  declare the variables used in the program    
    string name;
    int numOfVolunteers;
    int numOfBoxesSold;
    int totalNumOfBoxesSold;
    double costOfOneBox;

    cout << fixed << showpoint << setprecision(2);

//  Prompt the user to enter the data ending with -1    
    cout << "Enter each volunteer's name and the amount of boxes sold by each volunteer, ending with -1: " << endl;

//  Initialize the variables totalNumOfBoxesSold and numOfVolunteers.
    totalNumOfBoxesSold = 0;
    numOfVolunteers = 0;

//  Read the first name and store it in name
    cin >> name;

//  Check whether name is not equal to SENTINEL. (The variable name is the loop control variable.)
//  If name is not equal to SENTINEL, the body of the while loop executes.
    while (name != SENTINEL)
    {
//  Read and store the number of boxes sold by the student in the variable numOfBoxesSold        
        cin >> numOfBoxesSold;
//  Update the value of totalNumOfBoxesSold by adding numOfBoxesSold to it        
        totalNumOfBoxesSold = totalNumOfBoxesSold + numOfBoxesSold;

//  Increments the value of numOfVolunteers by 1
        numOfVolunteers++;
//  Read and store the next name into name        
        cin >> name;
    }

    cout << endl;

    cout << "The total number if boxes sold: " << totalNumOfBoxesSold << endl;

    cout << "Enter the cost of one box: ";
    cin >> costOfOneBox;
    cout << endl;

    cout << "The total money made by selling cookies: $" << totalNumOfBoxesSold * costOfOneBox << endl;

    if (numOfVolunteers != 0)
        cout << "The average number of boxes sold by each volunteer: " << totalNumOfBoxesSold / numOfVolunteers << endl;
    else
        cout << "No input. " << endl;

    return 0;

}