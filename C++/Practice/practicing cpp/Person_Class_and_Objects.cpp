#include <iostream>
#include <vector>
using namespace std;

class Person
{
    public:
        string name;
        string surname;
        int age;
        string gender;
    
        Person()
        {
            name = "Unknown";
            surname = "Unknown";
            age = 0;
            gender = "Unknown";
        }

        Person(string p_name, string p_surname, int p_age, string p_gender)
        {
            name = p_name;
            surname = p_surname;
            age = p_age;
            gender = p_gender;
        }

        void displayInfo()
        {
            cout << "Name: " << name << endl;
            cout << "Surname: " << surname << endl;
            cout << "Age: " << age << endl;
            cout << "Gender: " << gender << endl;
            cout << " \n" << endl;
        }
};

int main()  {
/* ___________________________________________________________________________________________________________*/
    // Person Objects

    Person GB("Godfrey", "Bruce", 35, "Male");
    Person KMB("Kyle", "Bruce", 9, "Female");
    Person WB("Wade", "Bruce", 31, "Male");
    Person DC("Desnay", "Christians", 32, "Female");

/* ___________________________________________________________________________________________________________*/
    // Containerization 

    vector<Person> p_list;

    p_list.push_back(GB);
    p_list.push_back(KMB);
    p_list.push_back(WB);
    p_list.push_back(DC);

/* ___________________________________________________________________________________________________________*/

// Processing
// Clear the entire vector
    // p_list.clear();

// Erase the element at position 1
   // p_list.erase(p_list.begin() +1);

// Erase a middle object from the vector in this case [2]
   // p_list.erase(p_list.begin() +2, p_list.begin() + 3);

// Insert a new object at a specific position
// Second Line shows how to add n numnber of copies of the object you're inserting, here i used 4 but commented it out in this case.
    p_list.insert(p_list.begin() + 1, Person("Joyce", "Bruce", 50, "Female"));
    // p_list.insert(p_list.begin() + 1, 4, Person("Joyce", "Bruce", 50, "Female"));
    



//





/* ___________________________________________________________________________________________________________*/

// Output Section
// Display info outputs
    //GB.displayInfo();

// Dipslay contents of p-list
    for (Person i : p_list)
    {
        i.displayInfo();
    }
   
    // cout << "Here is the name of the first object in the p_list vector:\n "<< p_list.at(0).name << endl;
    // cout << "Testing to see the value of p_list(1):\n " << p_list.at(1).name << endl;


    /* ___________________________________________________________________________________________________________*/


    cout << "\nPress Enter to exit...";
    cin.get();
    
    return 0;
};