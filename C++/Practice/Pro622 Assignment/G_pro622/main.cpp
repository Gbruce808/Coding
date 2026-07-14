#include <iostream>
#include <vector>
#include <list>
#include <queue>
#include <stack>
#include <algorithm>
#include <limits>

#include "Engineer.h"
#include "Events.h"
#include "CitySystems.h"

int main() 
{
    //create Vector to store Engineer objects
    std::vector<Engineer> engineers;

    //Create Engineer Objects
    engineers.push_back(Engineer("ENG001", "Clint", encryptPassword("cl!nT001"), "High"));
    engineers.push_back(Engineer("ENG002", "Lesley", encryptPassword("L35ley99"), "Medium"));
    engineers.push_back(Engineer("ENG003", "Miya", encryptPassword("M1y@#003"), "Low"));
    engineers.push_back(Engineer("ENG004", "Kimmy", encryptPassword("K1mmy1994"), "Low"));

    //--Login system--
    std::string inputUsername;
    std::string inputPassword;
    std::cout << "\n--- LOGIN SYSTEM ---\n";
    std::cout << "Enter username: ";
    std::cin >> inputUsername;
    std::cout << "Enter Password: ";
    std::cin >> inputPassword;

    inputPassword = encryptPassword(inputPassword);

    auto it = std::find_if(engineers.begin(), engineers.end(), [&](const Engineer& eng) {
        return eng.getUsername() == inputUsername && eng.getPassword() == inputPassword;
    });

    if (it != engineers.end()) {
        std::cout << "\nLogin Successful!\nWelcome, " << it->getUsername() << std::endl;

        // ---- CITY MANAGEMENT ----
        std::vector<int> sensorData = {120, 135, 110};
        std::list<std::string> cityLogs = {"Power surge detected", "Traffic congestion high", "Emergency alert triggered"};

        sensorData.pop_back();
        cityLogs.pop_front();

        // ---- EVENT System ---- 
        std::queue<Event> eventQueue;
        std::stack<EmergencyEvent> emergencyStack;

        eventQueue.push(Event("Traffic accident on Stanford Road"));
        eventQueue.push(Event("Power failure in Walmer"));        
        emergencyStack.push(EmergencyEvent("Fire in the Couga"));
        
        // Polmorphic behavior example
        std::vector<CityComponent*> systems;
        systems.push_back(new PowerSystem(1, "PowerGrid", 75.5));
        systems.push_back(new SecuritySystem(4, "City Security", 3));

        for (CityComponent* sys : systems) {
            sys->processEvent();
            delete sys;
        
        std::cout << "\nPress Enter to exit...";
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        std::cin.get();

        }
    } else {
        std::cout << "\nLogin failed!\n";
    }
    
    return 0;
}