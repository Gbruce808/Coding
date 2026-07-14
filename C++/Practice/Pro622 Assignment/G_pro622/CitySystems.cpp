#include "CitySystems.h"

// Base class Implemntation
CityComponent::CityComponent(int id, std::string n) : componentID(id), name(n) 
{}
    void CityComponent::activate() 
    {
        std::cout << name << " activated\n";
    }
    void CityComponent::deactivate()
    {
        std::cout << name << " deactivated\n";
    }
    std::string CityComponent::getStatus() 
    {
        return "Running";
    }
    void CityComponent::processEvent() 
    {
        std::cout << "Processing event\n";
    }

CityComponent::~CityComponent()
{}

// Derived Class Implementations: Overriding base functionality with specific messages
PowerSystem::PowerSystem(int id, std::string n, double p) : CityComponent(id, n), powerLevel(p)
{}
    void PowerSystem::processEvent() 
    {
        std::cout << "PowerSystem handling power event\n";
    }
    TransportSystem::TransportSystem(int id, std::string n, int t) : CityComponent(id, n), trafficFlow(t) 
    {}
    void TransportSystem::processEvent() 
    {
        std::cout << "TransportSystem managing traffic\n";
    }
HealthSystem::HealthSystem(int id, std::string n, int h) : CityComponent(id, n), hospitalCnt(h)
{}
    void HealthSystem::processEvent() 
    {
        std::cout << "HealthSystem providing care\n";
    }
    SecuritySystem::SecuritySystem(int id, std::string n, int t) : CityComponent(id, n), threatLevel(t) 
    {}
    void SecuritySystem::processEvent()
    {
        std::cout << "SecuritySystem monitoring threats\n";
    }