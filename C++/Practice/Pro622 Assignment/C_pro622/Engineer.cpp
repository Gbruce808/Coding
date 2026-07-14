#include "Engineer.h"
#include <algorithm>

Engineer::Engineer(std::string id, std::string usr, std::string psw, std::string clrlvl)
{
    engineerID = id;
    username = usr;
    encryptedPassword = psw;
    clearanceLevel = clrlvl;
}

std::string Engineer::getEngineerID() const {
    return engineerID;
}

std::string Engineer::getUsername() const {
    return username;
}

std::string Engineer::getPassword() const {
    return encryptedPassword;
}

std::string Engineer::getClearanceLevel() const {
    return clearanceLevel;
}

std::string encryptPassword(std::string password)
{
    std::reverse(password.begin(), password.end());
    return password;
}