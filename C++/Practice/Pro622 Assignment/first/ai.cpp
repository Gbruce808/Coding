#include <iostream>
#include <string>
#include <algorithm>
#include <vector>
#include <list> 
#include <queue>
#include <stack>
#include <map>
#include <numeric>
#include <fstream>

// +_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_
// CLASSES
// +_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_+_

//Create Engineer class with the attributes mentioned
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

// Create class for Events 
class Event
{
    private:
        std::string type;
        int priority; 

    public:
        Event(std::string t, int p) : type(t), priority(p) 
        {}

        std::string getType() const
        {
            return type;
        }

        int getPriority() const
        {
            return priority;
        }
};

// Create Emergency Event class
class EmergencyEvent
{
    private:
        std::string description;

    public:
        EmergencyEvent(std::string d) : description(d)
        {}

        std:: string getDescription() const 
        {
            return description;
        }
};




// Base Class
class CityComponent
{
protected:
    int componentID;
    std::string name;

public:
    // Constructor
    CityComponent(int id, std::string n) : componentID(id), name(n) {}

    // Virtual destructor (important for polymorphism)
    virtual ~CityComponent() {}

    // Common functions
    void activate()
    {
        std::cout << name << " activated\n";
    }

    void deactivate()
    {
        std::cout << name << " deactivated\n";
    }

    std::string getStatus() const
    {
        return name + " is running";
    }

    // Virtual function
    virtual void processEvent() = 0; // pure virtual (forces override)
};


// Power System
class PowerSystem : public CityComponent
{
private:
    double powerLevel;

public:
    PowerSystem(int id, std::string n, double p)
        : CityComponent(id, n), powerLevel(p) {}

    void processEvent() override
    {
        std::cout << "PowerSystem handling power event. Level: "
                  << powerLevel << "\n";
    }

    void supplyPower()
    {
        std::cout << "Supplying power...\n";
    }
};


// Transport System
class TransportSystem : public CityComponent
{
private:
    int trafficFlow;

public:
    TransportSystem(int id, std::string n, int t)
        : CityComponent(id, n), trafficFlow(t) {}

    void processEvent() override
    {
        std::cout << "TransportSystem managing traffic. Flow: "
                  << trafficFlow << "\n";
    }

    void manageTraffic()
    {
        std::cout << "Managing traffic...\n";
    }
};


// Health System
class HealthSystem : public CityComponent
{
private:
    int hospitalCnt;

public:
    HealthSystem(int id, std::string n, int h)
        : CityComponent(id, n), hospitalCnt(h) {}

    void processEvent() override
    {
        std::cout << "HealthSystem responding. Hospitals: "
                  << hospitalCnt << "\n";
    }

    void provideCare()
    {
        std::cout << "Providing healthcare...\n";
    }
};


// Security System
class SecuritySystem : public CityComponent
{
private:
    int threatLevel;

public:
    SecuritySystem(int id, std::string n, int t)
        : CityComponent(id, n), threatLevel(t) {}

    void processEvent() override
    {
        std::cout << "SecuritySystem monitoring threats. Level: "
                  << threatLevel << "\n";
    }

    void monitorCity()
    {
        std::cout << "Monitoring city...\n";
    }
};





















//------------------------------------------------------------------------------------------------------------------------------------
//------------------------------------------------------------------------------------------------------------------------------------
//------------------------------------------------------------------------------------------------------------------------------------
//------------------------------------------------------------------------------------------------------------------------------------
//------------------------------------------------------------------------------------------------------------------------------------



// function to encrypt password

std::string encryptPassword(std::string password)
{
    std::reverse(password.begin(), password.end());
    return password;
}

// Login Function
bool login(const std::vector<Engineer>& engineers, std::string usr, std::string psw)
{
    std::string encryptedInput = encryptPassword(psw);

    auto it = std::find_if(engineers.begin(), engineers.end(),
        [&](const Engineer& engineer)
        {
            return engineer.getUsername() == usr &&
                   engineer.getPassword() == encryptedInput;
        });

    if (it != engineers.end())
    {
        std::cout << "Login successful!\n";
        std::cout << "Clearance Level: " << it->getClearanceLevel() << "\n";
        return true;
    }

    std::cout << "Login failed.\n";
    return false;
}

// Save Engineers to file
void saveEngineers(const std::vector<Engineer>& engineers)
{
    std::ofstream file("engineers.dat");

    for (const auto& e : engineers)
    {
        file << e.getEngineerID() << "," << e.getUsername() << "," << e.getPassword() << "," << e.getClearanceLevel() << "\n";
    }

    file.close();
}


// Load Enginees from file
std::vector<Engineer> loadEngineers()
{
    std::vector<Engineer> engineers;
    std::ifstream file("engineers.dat");

    std::string id, username, password, clearance;

    while ( getline(file, id, ',')&&
            getline(file, username, ',')&&
            getline(file, password, ',')&&
            getline(file, clearance))

            {
                engineers.push_back(Engineer(id, username, password, clearance));
            }
            file.close();
            return engineers;
}

// Save Events

void saveEvents(const std::vector<Event>& events)
{
    std::ofstream file("events.dat");

    for (const auto& e : events)
    {
        file << e.getType() << "," << e.getPriority() << "\n";
    }
    file.close();
}

// Export logs

void exportLogs(const std::list<std::string>& logs)
{
    std::ofstream file("city_logs.csv");

    file << "Log Entries\n";

    for (const auto& log : logs)
    {
        file << log << "\n";
    }

    file.close();
}


// Config text file

void saveConfig()
{
    std::ofstream file("config.txt");

    file << "SystemMode=ACTIVE\n";
    file << "MaxUsers=100\n";

    file.close();
}

// save city logs
void saveLogsDAT(const std::list<std::string>& logs)
{
    std::ofstream file("city_logs.dat");

    for (const auto& log : logs)
    {
        file << log << "\n";
    }

    file.close();
}


// Load city logs

std::list<std::string> loadLogsDAT()
{
    std::list<std::string> logs;
    std::ifstream file("city_logs.dat");

    std::string line;

    while (getline(file, line))
    {
        logs.push_back(line);
    }

    file.close();
    return logs;
}


//---------------------------------------------------------------------------------------------------------------------------------
//---------------------------------------------------------------------------------------------------------------------------------
//---------------------------------------------------------------------------------------------------------------------------------
//---------------------------------------------------------------------------------------------------------------------------------
//---------------------------------------------------------------------------------------------------------------------------------

int main () 
{
    // Store Engineer Objects in a vector called engineers
    std::vector<Engineer> engineers;
    
    engineers.push_back(Engineer("ENG001", "Clint", encryptPassword("cl!nT001"), "High"));
    engineers.push_back(Engineer("ENG002", "Lesley", encryptPassword("L35ley99"), "Medium"));
    engineers.push_back(Engineer("ENG003", "Miya", encryptPassword("M1y@#003"), "Low"));
    engineers.push_back(Engineer("ENG004", "Kimmy", encryptPassword("K1mmy1994"), "Low"));

    //Login System 
    std::string username, password;

    std::cout << "Enter username: ";
    std::cin >> username;

    std::cout << "Enter password: ";
    std::cin >> password;

    login(engineers, username, password);

    // City Data Management

    // 2.1 Store sensor reading in a vector (fast access 0(1))
    std::vector<int> sensorReadings;

    // Linked list for historical logs 
    std::list<std::string> cityLogs;

    // insert new data 
    sensorReadings.push_back(75);
    cityLogs.push_back("Traffic Spike detected");
    
    // Remove old sensor data
    sensorReadings.erase(sensorReadings.begin());

    // remove old logs
    cityLogs.pop_front();
    
    // Traverse vector
    for (int reading : sensorReadings)
    {
        std::cout << "Reading: " << reading << "\n";
    }

    // Traverse linked list
    for (const std::string& log : cityLogs)
    {
        std::cout << "Log: " << log << "\n";
    }
    
    // Event System
    std::queue<Event> eventQueue;

    eventQueue.push(Event("Traffic Alert", 2));
    eventQueue.push(Event("Power Outage", 3));
    eventQueue.push(Event("Network Overload", 1));
    eventQueue.push(Event("Weather Alert", 2));
    
    // Event Queue (FIFO)
    while (!eventQueue.empty())
    {
        Event current = eventQueue.front();
        std::cout << "Processing: " << current.getType() << "(Priority: " << current.getPriority() << ")\n";
        eventQueue.pop();
    }
    
    std::stack<EmergencyEvent> emergencyStack;

    emergencyStack.push(EmergencyEvent("Power Loss in the City"));
    emergencyStack.push(EmergencyEvent("Bridge collapse"));

    // Emergency Override Stack (LIFO)
    while (!emergencyStack.empty())
    {
        std::cout << "Resolving:" << emergencyStack.top().getDescription() <<"\n";
        emergencyStack.pop();
    }

    // EXAMPLE events
    std::vector<Event> eventList;

    eventList.push_back(Event("Traffic Alert", 2));
    eventList.push_back(Event("Power Outage", 3));
    eventList.push_back(Event("Network Overload", 1));
    eventList.push_back(Event("Weather Alert", 2));

    // Sort by priority (highest first)
    std::sort
    (
        eventList.begin(), eventList.end(), [](const Event& a, const Event& b)
    {
        return a.getPriority() > b.getPriority();
    }
    );

    // Loading into queue
    for (const auto& e : eventList)
    {
        eventQueue.push(e);
    }

   // Polymorphism (store different systems in one container)
    std::vector<CityComponent*> systems;

    systems.push_back(new PowerSystem(1, "Power Grid", 85.5));
    systems.push_back(new TransportSystem(2, "Transport Network", 120));
    systems.push_back(new HealthSystem(3, "Healthcare", 10));
    systems.push_back(new SecuritySystem(4, "Security", 5));

    // Demonstrate polymorphism
    for (auto system : systems)
    {
        system->activate();
        system->processEvent(); // calls correct overridden function
        std::cout << system->getStatus() << "\n\n";
    }

    // Cleanup
    for (auto system : systems)
    {
        delete system;
    }

    // Example data temp

    std::vector<int> sensorData = {75, 90, 60, 85, 100, 55};
    std::vector<std::string> events = {"traffic", "Power", "Network", "Power", "Weather"};

    // Sort data
    std::sort(sensorData.begin(), sensorData.end());

    // Finding lowest value
    auto minVal = std::min_element(sensorData.begin(), sensorData.end());

    // Finding highest value
    auto maxVal = std::max_element(sensorData.begin(), sensorData.end());

    // Count critical alerts
    int criticalCount = std::count_if(sensorData.begin(), sensorData.end(),
        [](int value)
    {
        return value > 80;
    });

    auto it = std::find(events.begin(), events.end(), "Power");

    // Display results
    std::cout << "Sorted Data: ";
    for (int val : sensorData)
    {
        std::cout << val << " ";
    }

    std::cout << "\nMin Value: " << *minVal;
    std::cout << "\nMax Value: " << *maxVal;
    std::cout << "\nCritical Count: " << criticalCount;

    if (it != events.end())
    {
        std::cout << "\nEvent 'Power' found";
    }
    else
    {
        std::cout << "\nEvent not found";
    }  

    // Example data
    std::vector<std::string> processedEvents = { "Traffic", "Power", "Network", "Power", "Weather", "Power"};
    std::vector<std::string> emergencyEvents = { "Fire", "Accident", "Fire", "Fire", "Flood"};
    std::vector<double> responseTimes = {1.2, 2.5, 1.8, 3.0, 2.2};

    // Total Processed Events
    int totalEvents = processedEvents.size();

    // Frequency of emergency events
    std::map<std::string, int> emergencyCount;

    for (auto it = emergencyEvents.begin(); it != emergencyEvents.end(); ++it)
    {
        emergencyCount[*it]++;
    }

    //Find most occuring emergency
    auto mostCommon = std::max_element(
        emergencyCount.begin(), emergencyCount.end(),
        [] (const std::pair<std::string, int>& a, const std::pair<std::string, int>& b)
        {
            return a.second < b.second;
        }
    );


    // Save data
    saveEngineers(engineers);
    saveEvents(eventList);
    exportLogs(cityLogs);
    saveConfig();
    saveLogsDAT(cityLogs);

    std::list<std::string> loadedLogs = loadLogsDAT();

    std::cout << "\nLoaded Logs:\n";

    for (const auto& log : loadedLogs)
    {
        std::cout << log << "\n";
    }


    // Load engineers back (example)
    std::vector<Engineer> loadedEngineers = loadEngineers();
    std::cout << "\nLoaded Engineers:\n";
    for (const auto& e : loadedEngineers)
    {
        std::cout << e.getUsername() << " (" << e.getClearanceLevel() << ")\n";
    }

    while (true)
        {
            // your whole program here
            std::cout << "\nPress 0 to exit or any other key to restart: ";
            int choice;
            std::cout << "\nPress 0 to exit: ";
            std::cin >> choice;

            if (choice == 0)
                break;
        }

    return 0;
}