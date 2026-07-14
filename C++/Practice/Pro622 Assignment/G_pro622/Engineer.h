#ifndef ENGINEER_H
#define ENGINEER_H

#include <string>
#include <algorithm>

//Create Engineer class 
class Engineer 
{
    private:
        std::string engineerID;
        std::string username;
        std::string encryptedPassword;
        std::string clearanceLevel;

    public:
        //Constructor
        Engineer(std::string id, std::string usr, std::string psw, std::string clrlvl);
            std::string getEngineerID() const;
            std::string getUsername() const;
            std::string getPassword() const;
            std::string getClearanceLevel() const;
};

// Encryption utility
std::string encryptPassword(std::string password);

#endif