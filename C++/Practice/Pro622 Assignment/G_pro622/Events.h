#ifndef EVENTS_H
#define EVENTS_H

#include <string>

class Event {
public:
    std::string description;
    Event(const std::string& desc) : description(desc) {}
};

class EmergencyEvent {
public:
    std::string description;
    EmergencyEvent(const std::string& desc) : description(desc) {}
};

#endif