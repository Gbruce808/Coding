#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

class Engineer {
private:
    std::string engineerID;
    std::string username;
    std::string encryptedPassword;
    std::string clearanceLevel;

public:
    Engineer(const std::string& id,
             const std::string& user,
             const std::string& password,
             const std::string& clearance)
        : engineerID(id),
          username(user),
          encryptedPassword(password),
          clearanceLevel(clearance) {}

    std::string getUsername() const {
        return username;
    }

    std::string getEncryptedPassword() const {
        return encryptedPassword;
    }

    std::string getClearanceLevel() const {
        return clearanceLevel;
    }
};

// Simple "encryption" function (for demonstration)
std::string encrypt(const std::string& password) {
    std::string result = password;
    for (char& c : result) {
        c += 1; // shift each character by 1
    }
    return result;
}

int main() {
    std::vector<Engineer> engineers;

    // Adding engineers (store encrypted passwords)
    engineers.emplace_back("ENG001", "alice", encrypt("pass123"), "High");
    engineers.emplace_back("ENG002", "bob", encrypt("abc456"), "Medium");

    std::string inputUsername;
    std::string inputPassword;

    std::cout << "Enter username: ";
    std::cin >> inputUsername;

    std::cout << "Enter password: ";
    std::cin >> inputPassword;

    std::string encryptedInput = encrypt(inputPassword);

    // Search using std::find_if (linear search O(n))
    auto it = std::find_if(engineers.begin(), engineers.end(),
        [&](const Engineer& eng) {
            return eng.getUsername() == inputUsername &&
                   eng.getEncryptedPassword() == encryptedInput;
        });

    if (it != engineers.end()) {
        std::cout << "Login successful!\n";
        std::cout << "Clearance level: " << it->getClearanceLevel() << "\n";
    } else {
        std::cout << "Login failed!\n";
    }

    return 0;
}