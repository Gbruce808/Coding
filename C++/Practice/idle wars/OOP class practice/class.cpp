#include <iostream>
#include <string>
using namespace std;

class Human {
    private:
        string firstName;
        string secondName;
        string lastName;
        string sex;
        
        
    public:    
        int age;
        Human(string fName, string sName, string lName, string sexGender, int ageOld) {
            firstName = fName;
            secondName = sName;
            lastName = lName;
            sex = sexGender;
            age = ageOld;
        }

        string getFname() {
            cout << firstName << endl;
            return firstName;
        }
        string getSname() {
            cout << secondName << endl;
            return secondName;
        }

};

int main(){

// Init variables
    string name;
    string sname;
    string lname;
    string sex;
    int age;

// Objects

    Human BruceM1("Godfrey", "Esau", "Bruce", "Male", 74);
    Human BruceF1("Marilyn", "Catherine", "Bruce", "Female", 70);

// Functions
    name = BruceM1.getFname();
    name = BruceF1.getFname();

    BruceM1.age = BruceM1.age + 1;
    cout << BruceM1.age << endl;

    sname = BruceF1.getSname();
    

    return 0;

};
