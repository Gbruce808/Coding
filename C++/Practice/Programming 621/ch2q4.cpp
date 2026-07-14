// For each used car a salesperson sells, 
// the commission is paid as follows: $20 plus 30% of the selling price in excess of the cost of the car.
// Typically, the minimum selling price of the car is the cost of the car plus $200 and the maximum selling price is the cost of the car and $2,000.

// Write a program that prompts the user to enter 
    // the salesperson’s fixed commission, x
    // the percentage of the commission, x
    // the purchasing cost of the car, x
    // the minimum and maximum amount to be added to the purchasing cost to determine the minimum and maximum selling price, 
    // and outputs minimum and maximum selling price of the car and the salesperson’s commission range.

#include <iostream>
#include <cmath>
using namespace std;

int main()  {

    double car_cost;
    double car_price;
    double min_sell;
    double max_sell;
    double min_profit; 
    double max_profit;
    double fixed_commission;
    double sale_commission, sale_comm;
    double min_add, max_add, min_com, max_com;



    // Fixed commission
    cout << "Enter the fixed commission: " << endl;
    cin >> fixed_commission;

    // percentage of commission
    cout << "Enter percentage of commission: " << endl;
    cin >> sale_commission;
    sale_commission /= 100; 

    // Cost of car to company
    cout << "Cost of car to company: " << endl;
    cin >> car_cost;

  
    // Min and Max to be added
    cout << "Min add-on: " << endl;
    cin >> min_add;
    cout << "Max add-on: " << endl;
    cin >> max_add;

    //Selling price range
    min_sell = car_cost + min_add;
    max_sell = car_cost + max_add;

    cout << "Price range: " << min_sell << "-" << max_sell << endl;

    //Max and Min commission
    min_com = fixed_commission + (min_add * sale_commission);
    max_com = fixed_commission + (max_add * sale_commission);
    cout << "Commission range: " << min_com << "-" << max_com << endl;
    


    return 0;

}