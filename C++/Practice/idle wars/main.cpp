#include <iostream>

using namespace std;

int main()  {

    // My first Fighter object named Duncan and his attributes
    Fighter fighter1("Duncan", 67, 89, 5);
    Fighter fighter2("Liam", 82, 76, 7);
    Fighter fighter3("Noah", 55, 91, 8);
    Fighter fighter4("Ethan", 90, 60, 6);
    Fighter fighter5("Oliver", 73, 84, 4);


    // making sure the getName function returns the name of my fighter object
    cout << fighter1.getFighterName() << endl; 

    return 0;
}