#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
#include <list>
#include <queue>
#include <stack>

#include "Engineer.h"
#include "Event.h"
#include "CityComponent.h"

int main() 
{
    std::vector<Engineer> engineers;

    engineers.push_back(Engineer("ENG001", "Clint", encryptPassword("cl!nT001"), "High"));
    engineers.push_back(Engineer("ENG002", "Lesley", encryptPassword("L35ley99"), "Medium"));
    engineers.push_back(Engineer("ENG003", "Miya", encryptPassword("M1y@#003"), "Low"));
    engineers.push_back(Engineer("ENG004", "Kimmy", encryptPassword("K1mmy1994"), "Low"));

    std::string inputUsername;
    std::string inputPassword;

    std::cout << "\n--- LOGIN SYSTEM ---\n";
    std::cout << "Enter username: ";
    std::cin >> inputUsername;
    std::cout << "Enter Password: ";
    std::cin >> inputPassword;

    inputPassword = encryptPassword(inputPassword);

    auto it = std::find_if(engineers.begin(), engineers.end(), [&](const Engineer& eng) {
        return eng.getUsername() == inputUsername &&
               eng.getPassword() == inputPassword;
    });

    if(it != engineers.end())
    {
        std::cout << "\nLogin Successful!\n";
        std::cout << "Welcome, " << it->getUsername() << std::endl;

        std::vector<int> sensorData;
        std::list<std::string> cityLogs;

        sensorData.push_back(120);
        sensorData.push_back(135);
        sensorData.push_back(110);

        cityLogs.push_back("Power surge detected");
        cityLogs.push_back("Traffic congestion high");
        cityLogs.push_back("Emergency alert triggered");

        sensorData.pop_back();
        cityLogs.pop_front();

        std::cout << "\nSensor Data:\n";
        for (int data : sensorData)
        {
            std::cout << data << std::endl;
        }

        std::cout << "\nCity Logs:\n";
        for (const std::string& log : cityLogs)
        {
            std::cout << log << std::endl;
        }

        std::queue<Event> eventQueue;
        std::stack<EmergencyEvent> emergencyStack;

        eventQueue.push(Event("Traffic accident on Stanford Road"));
        eventQueue.push(Event("Power failure in Walmer"));
        eventQueue.push(Event("Network Overload CBD"));
        eventQueue.push(Event("Weather Alert: WARNING - Heavy rain"));

        emergencyStack.push(EmergencyEvent("Fire in the Couga"));
        emergencyStack.push(EmergencyEvent("Gas leak in Neave"));

        std::cout << "\nProcessing City events (FIFO Queue): \n";
        while (!eventQueue.empty())
        {
            std::cout << "Event: " << eventQueue.front().description << std::endl;
            eventQueue.pop();
        }

        std::cout << "\nProcessing emergenct Overrides (LIFO Stack): \n";
        while (!emergencyStack.empty())
        {
            std::cout << "Emergency: " << emergencyStack.top().description << std::endl;
            emergencyStack.pop();
        }

        std::vector<CityComponent*> systems;

        systems.push_back(new PowerSystem(1, "PowerGrid", 75.5));
        systems.push_back(new TransportSystem(2, "Traffic Control", 50));
        systems.push_back(new HealthSystem(3, "Hospital Network", 10));
        systems.push_back(new SecuritySystem(4, "City Security", 3));

        std::cout << "\nProcessing system event: \n";
        for (CityComponent* sys : systems)
        {
            sys->processEvent();
        }

        std::cout << "\nSorted Sensor Data\n";
        std::sort(sensorData.begin(), sensorData.end());
        for (int data : sensorData)
        {
            std::cout << data << std::endl;
        }

        auto minVal = std::min_element(sensorData.begin(), sensorData.end());
        auto maxVal = std::max_element(sensorData.begin(), sensorData.end());

        std::cout << "\nLowest value: " << *minVal << std::endl;
        std::cout << "Highest value: " << *maxVal << std::endl;

        int criticalCount = std::count_if(sensorData.begin(), sensorData.end(), [](int val)
        {
            return val > 130;
        });

        std::cout << "Critical alerts: " << criticalCount << std::endl;

        auto foundEvent = std::find_if(cityLogs.begin(), cityLogs.end(), [](const std::string& log)
        {
            return log.find("Traffic") != std::string::npos;
        });

        if (foundEvent != cityLogs.end())
        {
            std::cout << "Found event: " << *foundEvent << std::endl;
        }
        else
        {
            std::cout << "Event not found\n";
        }

        int totalEvents = 4;
        std::cout << "\nTotal events processed: " << totalEvents << std::endl;

        std::vector<std::string> emergencyTypes;
        emergencyTypes.push_back("Fire");
        emergencyTypes.push_back("Gas");
        emergencyTypes.push_back("Fire");

        int fireCount = std::count(emergencyTypes.begin(), emergencyTypes.end(), "Fire");
        int gasCount = std::count(emergencyTypes.begin(), emergencyTypes.end(), "Gas");

        if (fireCount > gasCount)
            std::cout << "Most common emergency: Fire\n";
        else
            std::cout << "Most common emergency: Gas\n";

        std::vector<double> responseTimes = {2.5, 3.0, 1.8, 2.2};

        double sum = 0;
        for (auto it = responseTimes.begin(); it != responseTimes.end(); ++it)
        {
            sum += *it;
        }

        double average = sum / responseTimes.size();
        std::cout << "Average response time: " << average << " seconds\n";

        int totalLoad = 0;
        for (auto it = sensorData.begin(); it != sensorData.end(); ++it)
        {
            totalLoad += *it;
        }

        std::cout << "System load summary: " << totalLoad << std::endl;

        // ---- FIXED EXIT OPTION ----
        int choice;

        while (true)
        {
            std::cout << "\n\n1. Exit\n";
            std::cout << "Enter choice: ";
            std::cin >> choice;

            if (std::cin.fail())
            {
                std::cin.clear();
                std::cin.ignore(1000, '\n');
                std::cout << "Invalid input. Try again.\n";
                continue;
            }

            if (choice == 1)
            {
                std::cout << "Exiting system...\n";
                break;
            }
            else
            {
                std::cout << "Invalid option. Try again.\n";
            }
        }
    }
    else
    {
        std::cout << "\nLogin failed!\n";
    }

    return 0;
}