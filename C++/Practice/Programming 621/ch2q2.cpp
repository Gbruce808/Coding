//Write a program that prompts the user to enter five test scores and then prints the average test score. 
//(Assume that the test scores are decimal numbers.)

#include <iostream>
using namespace std;

int main()  {

    double test_score1, test_score2, test_score3, test_score4, test_score5;
    double average_score;

    cout << "Please enter score for Test 1: " << endl;
    cin >> test_score1;

    cout << "Please enter score for Test 2: " << endl;
    cin >> test_score2;

    cout << "Please enter score for Test 3: " << endl;
    cin >> test_score3;

    cout << "Please enter score for Test 4: " << endl;
    cin >> test_score4;

    cout << "Please enter score for Test 5: " << endl;
    cin >> test_score5;

    average_score = ((test_score1 + test_score2 + test_score3 + test_score4 + test_score5) / 5);

    cout << "The average test score is : " << average_score << endl;

    return 0;





}