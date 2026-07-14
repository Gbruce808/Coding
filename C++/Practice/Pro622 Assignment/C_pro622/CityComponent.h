#ifndef CITYCOMPONENT_H
#define CITYCOMPONENT_H

#include <iostream>
#include <string>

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

        virtual void processEvent()
        {
            std::cout << "Processing event\n";
        }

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

#endif