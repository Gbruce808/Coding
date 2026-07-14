#ifndef ENGINEER_H
#define ENGINEER_H

#include <string>
#include <algorithm>

// Creating Engineer class
class Engineer 
{
    private:
        std::string engineerID;
        std::string username;
        std::string encryptedPassword;
        std::string clearanceLevel;

    public:
        // Constructor
        Engineer(std::string id, std::string usr, std::string psw, std::string clrlvl) {
            engineerID = id;
            username = usr;
            encryptedPassword = psw;
            clearanceLevel = clrlvl;
        }

        // create Getter functions
        std::string getEngineerID() const {
            return engineerID;
        }

        std::string getUsername() const {
            return username;
        }

        std::string getPassword() const {
            return encryptedPassword;
        }

        std::string getClearanceLevel() const {
            return clearanceLevel;
        }



};
        // function to encrypt password
        std::string encryptPassword(std::string password)
        {
            std::reverse(password.begin(), password.end());
            return password;
        }
#endif