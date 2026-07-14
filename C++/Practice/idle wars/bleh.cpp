#include <iostream>
#include <string>

using namespace std;

class Animal {
    private:
        string name;
        int legs;
        int nose;
        int eyes;

    public:

       Animal(string name, int legs, int nose, int eyes) {
            this->name = name;
            this->legs = legs;
            this->nose = nose;
            this->eyes = eyes;
        }

        Animal(string name, int eyes) {
            this->name = name;
            this->eyes = eyes;

            // default values
            legs = 0;
            nose = 0;
        }

        string getName() {
            return name;
        }

        int getNose() {
            return nose;
        }
        int getEyes() {
            return eyes;
        }
        int getLegs() {
            return legs;
        }
    };


int main() {
        
    Animal animal1("lion", 4, 1, 2);
    Animal animal2("Guppy", 2);

    cout << "Animal name: " << animal1.getName() << endl;
    cout << "Animal name: " << animal2.getName() << endl;
    cout << "Animal nose: " << animal1.getNose() << endl;
    cout << "Animal nose: " << animal2.getNose() << endl;
    cout << "Animal eyes: " << animal1.getEyes() << endl;
    cout << "Animal eyes: " << animal2.getEyes() << endl;
    cout << "Animal legs: " << animal1.getLegs() << endl;
    cout << "Animal legs: " << animal2.getLegs() << endl;

    return 0;
}