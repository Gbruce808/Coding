#ifndef FighterClass_h
#define FighterClass_h
#include <string>


// I created a class called Fighter
class Fighter {
    // Creating the class variables and making them private so that values cannot be directly accessed or modified from outside the class.
    private:
        std::string name;
        int atk;
        int def;
        int luck;
    // The constructor is made public to allowing new Fighter objects to be created outside the class
    public: 
        // a constructor template for how the Fighter object is built. note that the parameters are different but assigned to the corrosponding class variable
        Fighter(std::string name1, int atk1, int def1, int luck1) {
            name = name1;
            atk = atk1;
            def = def1;
            luck = luck1;
        }

        // Getter methods to allow the inspection of the objects attributes.
        std::string getFighterName() {
            return name;
        }

        int getFighterATK() {
            return atk;
        }

        int getFighterDEF() {
            return def;
        }

        int getFightLuck() {
            return luck;
        }


};



#endif