#include <iostream>

using namespace std;

int main()  {

    double length;
    double width;
    double area, perimeter;
    

    // Inputs
    cout << "Enter length: ";
    cin >> length;

    cout << "Enter width: ";
    cin >> width;


    //Calculations
    area = length * width;
    perimeter = 2 * (length + width);


    //Outputs
    cout << "Area calculated: " << static_cast<float>(area) << endl;

    cout << "Perimeter calculated: "<< static_cast<float>(perimeter) << endl;

    return 0;








}