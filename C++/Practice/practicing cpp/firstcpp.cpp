#include <iostream>
#include <string>
#include <limits>
using namespace std;

int getValidatedInput(const string& prompt) {                           //"This function returns an int. It takes one read-only string reference called prompt that it will use inside itself."
    int value;                                                          // "makes sure that the value is an integer"
    cout << prompt << endl;                                             // "prints the prompt to the console and the endl makes it so that we enter the value on the next line"

    while (!(cin >> value)) {                                           // "while the input is not an integer do the following"      
        cout << "Invalid input. Please enter a valid number: ";         // "prints an error message"
        cin.clear();                                                    // "clears the error flag on cin, resetting it to a usable state"
        cin.ignore(numeric_limits<streamsize>::max(), '\n');            // "ignores the rest of the line up to the next newline character, effectively discarding invalid input"
    }
    return value;                                                       // "returns the valid integer value to the caller"
}

int main() {
    int x = getValidatedInput("Please enter a number for x:");
    int y = getValidatedInput("Please enter a number for y:");
    int z = x + y;

    cout << "The sum of x and y is: " << z << endl;
    return 0;
}
