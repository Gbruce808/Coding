#ifndef EVENT_H
#define EVENT_H

#include <string>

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

#endif