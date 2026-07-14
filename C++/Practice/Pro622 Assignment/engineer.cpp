#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
#include <list>
#include <queue>
#include <stack>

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

// Create City event
class Event
{
    public:
        std::string description;

        Event(const std::string& desc) : description(desc) 
        {}
};

//  Create Emergency override event 
class EmergencyEvent 
{
    public:
    std::string description;

    EmergencyEvent(const std::string& desc) : description(desc)
    {}
};

// City Component Class
class CityComponent
{
    protected:
        int componentID;
        std::string name;

    public:
        CityComponent(int id, std::string n)
        {
            componentID = id;
            name = n;
        }

        virtual void activate()
        {
            std::cout << name << "activated\n";
        }

        virtual void deacticate()
        {
            std::cout << name << "deactivated\n";
        }

        virtual std::string getStatus()
        {
            return "Running";
        }

        // requiredVirtual function
        virtual void processEvent()
        {
            std::cout << "Processing event\n";
        }

        // virtual destructor
        virtual ~CityComponent() 
        {}
};

// Powersystem child class
class PowerSystem : public CityComponent
{
    private:
        double powerLevel;

    public:
        PowerSystem(int id, std::string n, double p)
            : CityComponent(id, n)
            {
                powerLevel = p;
            }

            void processEvent() override
            {
                std::cout << "PowerSystem handling power event\n";
            }
};

// Transport System child class
class TransportSystem : public CityComponent
{
    private:
        int trafficFlow;

    public:
        TransportSystem(int id, std::string n, int t)
            : CityComponent(id, n)
        {
            trafficFlow = t;
        }

        void processEvent() override
        {
            std::cout << "TransportSystem managing traffic\n";
        }
};

// Healthsystem child class
class HealthSystem : public CityComponent
{
    private:
    int hospitalCnt;

    public:
        HealthSystem(int id, std::string n, int h)
            : CityComponent(id, n)
        {
            hospitalCnt = h;
        }

        void processEvent() override
        {
            std::cout << "HealthSystem providing care\n";
        }
};

// SecuritySystem child class
class SecuritySystem : public CityComponent
{
    private:
        int threatLevel;

    public:
        SecuritySystem(int id, std::string n, int t)
            : CityComponent(id, n)
        {
            threatLevel = t;
        }

        void processEvent() override
        {
            std::cout << "SecuritySystem monitoring threats\n";
        }
};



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

        // ---- CITY MANAGEMENT ----
        std::vector<int> sensorData;
        std::list<std::string> cityLogs;

        // Adding DATA
        sensorData.push_back(120);
        sensorData.push_back(135);
        sensorData.push_back(110);

        cityLogs.push_back("Power surge detected");
        cityLogs.push_back("Traffic congestion high");
        cityLogs.push_back("Emergency alert triggered");

        // Removing DATA
        sensorData.pop_back();
        cityLogs.pop_front();

        // Displaying the sensor data
        std::cout << "\nSensor Data:\n";
        for (int data : sensorData)
        {
            std::cout << data << std::endl;
        }

        // Displaying logs
        std::cout << "\nCity Logs:\n";
        for (const std::string& log : cityLogs)
        {
            std::cout << log << std::endl;
        }

        // ---- EVENT System ---- 
        std::queue<Event> eventQueue;
        std::stack<EmergencyEvent> emergencyStack;

        // Adding events to the queue first in first out
        eventQueue.push(Event("Traffic accident on Stanford Road"));
        eventQueue.push(Event("Power failure in Walmer"));
        eventQueue.push(Event("Network Overload CBD"));
        eventQueue.push(Event("Weather Alert: WARNING - Heavy rain"));

        // Adding emergency overrides to the stack (Last in first out)
        emergencyStack.push(EmergencyEvent("Fire in the Couga"));
        emergencyStack.push(EmergencyEvent("Gas leak in Neave"));

        // Event Processing FIFO
        std::cout << "\nProcessing City events (FIFO Queue): \n";
        while (!eventQueue.empty())
        {
            std::cout << "Event: " << eventQueue.front().description << std::endl;
            eventQueue.pop();
        }

        // Emergency Event Processing LIFO
        std::cout << "\nProcessing emergenct Overrides (LIFO Stack): \n";
        while (!emergencyStack.empty())
        {
            std::cout << "Emergency: " << emergencyStack.top().description << std::endl;
            emergencyStack.pop();
        }

        // ---- CITY COMPONENT SYSTEM --- 
        // Base Class pointers (polymorphism)
        std::vector<CityComponent*> systems;

        systems.push_back(new PowerSystem(1, "PowerGrid", 75.5));
        systems.push_back(new TransportSystem(2, "Traffic Control", 50));
        systems.push_back(new HealthSystem(3, "Hospital Network", 10));
        systems.push_back(new SecuritySystem(4, "City Security", 3));

        //Polymorphic behavior
        std::cout << "\nProcessing system event: \n";
        for (CityComponent* sys : systems)
        {
        
            // call correct overriden function
            sys->processEvent();
        }



        // ---- STL Algorithms ----

        // Sort sensor data
        std::cout << "\nSorted Sensor Data\n";
        for (int data : sensorData)
        {
            std::cout << data << std::endl;
        }

        // Find min and max
        auto minVal = std::min_element(sensorData.begin(), sensorData.end());
        auto maxVal = std::max_element(sensorData.begin(), sensorData.end());

        std::cout << "\nLowest value: " << *minVal << std::endl;
        std::cout << "Highest value: " << *maxVal << std::endl;

        // Count critical alerts (example: values > 130)
        int criticalCount = std::count_if(sensorData.begin(), sensorData.end(), [](int val)
        {
            return val > 130;
        });

        std::cout << "Critical alerts: " << criticalCount << std::endl;


        // Search for specific event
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
        // ---- SYSTEM REPORTS & ANALYTICS ----

        // Total events processed
        int totalEvents = 4; // we added 4 queue events earlier
        std::cout << "\nTotal events processed: " << totalEvents << std::endl;


        // Most common emergency type (simple version)
        std::vector<std::string> emergencyTypes;
        emergencyTypes.push_back("Fire");
        emergencyTypes.push_back("Gas");
        emergencyTypes.push_back("Fire");

        // count occurrences using algorithm
        int fireCount = std::count(emergencyTypes.begin(), emergencyTypes.end(), "Fire");
        int gasCount = std::count(emergencyTypes.begin(), emergencyTypes.end(), "Gas");

        if (fireCount > gasCount)
            std::cout << "Most common emergency: Fire\n";
        else
            std::cout << "Most common emergency: Gas\n";


        // Average response time (dummy data)
        std::vector<double> responseTimes = {2.5, 3.0, 1.8, 2.2};

        double sum = 0;
        for (auto it = responseTimes.begin(); it != responseTimes.end(); ++it)
        {
            sum += *it;
        }

        double average = sum / responseTimes.size();
        std::cout << "Average response time: " << average << " seconds\n";


        // System load summary (using sensor data)
        int totalLoad = 0;
        for (auto it = sensorData.begin(); it != sensorData.end(); ++it)
        {
            totalLoad += *it;
        }

        std::cout << "System load summary: " << totalLoad << std::endl;

    }
    else
    {
        std::cout << "\nLogin failed!\n";
    }

    


    return 0;
}