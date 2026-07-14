// A milk carton can hold 3.78 liters of milk
// Each morning, a dairy farm ships cartons of milk to a local grocery store.
// The cost of producing one liter of milk is $0.38 and the profit of each carton is $0.27

// Write a program that does the following:
// a) Prompts the user to enter a total amount of milk produced in the morning.
// b) Outputs the number of milk cartons needed to hold milk.
// c) Outputs the cost of producing milk.
// d) Outputs the profit for producing milk. 


#include <iostream>
#include <cmath>
using namespace std;

int main() {

    const double MILK_CARTON_CAPACITY = 3.78, COST_PER_LITER = 0.38, PROFIT_PER_CARTON = 0.27;
    double daily_total;
    int cartons_needed;


    cout << "Enter the total amount of milk produced today: " << endl;
    cin >> daily_total;

    cartons_needed =  ceil(daily_total / MILK_CARTON_CAPACITY);
    cout << "Number of Milk cartons needed: " << cartons_needed << endl;

    cout << "Production costs: " << daily_total * COST_PER_LITER << endl;    

    cout << "Profits expected: " << cartons_needed * PROFIT_PER_CARTON << endl;
    

    return 0;

}