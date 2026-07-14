#ifndef CITY_SYSTEMS_H
#define CITY_SYSTEMS_H

#include <iostream>
#include <string>

//This header file contains the base and derived classes for the city's infrastructure.

// Create Componet (base)class which uses virtual functions to allow for polymorphism
class CityComponent
{
    protected:
        int componentID;
        std::string name;

    public:
        CityComponent(int id, std::string n);
        // Virtual methods
        virtual void activate();
        virtual void deactivate();
        virtual std::string getStatus();
        virtual void processEvent();
        // Virtual deconstructor for base class
        virtual ~CityComponent();
};

// create class for electrical infrastructure
class PowerSystem : public CityComponent
{
    private:
        double powerLevel;
    public:
        PowerSystem(int id, std::string n, double p);
        void processEvent() override;
};

// create class for TransportSystem
class TransportSystem : public CityComponent
{
    private:
        int trafficFlow;
    public:
        TransportSystem(int id, std::string n, int t);
        void processEvent() override;
};

// Create class for Healthcare System
class HealthSystem : public CityComponent
{
    private:
        int hospitalCnt;
    public:
        HealthSystem(int id, std::string n, int h);
        void processEvent() override;
};

// Create class for SecuritySystem
class SecuritySystem : public CityComponent
{
    private:
        int threatLevel;
    public:
        SecuritySystem(int id, std::string n, int t);
        void processEvent() override;
};

#endif