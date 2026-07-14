#include <iostream>
using namespace std;




class clockType {
    public: 

        // Place the function prototype of the funcitons setTime, getTime, printTime,
        // incrementSeconds, incrementMinutes, incrementHours and equalTime as described earlier, here.

        void setTime(int hours, int minutes, int seconds);
        // Funciton to set the time
        // The time is set according to the parameters
        // Postcondition: hr = hours, min = minutes, sec = seconds
        // The function checks whether the valies of hours, minutes and seconds are valid.
        // If a value is invalid the default value 0 is assigned.

        void getTime(int& hours, int& minutes, int&seconds) const;
        // Function to return the time
        // Postcondition: hours = hr; minutes = min; seconds = sec

        void printTime() const;
        // Function to print the time
        // Postcondition: Time is printed in the form hh:mm:ss

        void incrementSeconds();
        // Function to increment the time by one second
        // Postcondition: The time is incremented by one second.
        // If the before-incremetn time is 23:59:59
        // Its reset to 00:00:00

        void incrementMinutes();
        // Function to increment the time by one minute
        // Postcondition: The time is incremented by one minute.
        // If the before incremented time is 23:59:41
        // Its reset to 00:00:41

        void incrementHours();
        // Function to increment the time by one hour
        // Postcondition: The time is incremented by one hour. 
        // If the before-increment time is 23:45:53 
        // It's reset to 00:45:53.

        bool equalTime(const clockType& otherClock) const;
        // Fucntion to compare the two times
        // Postcondition: returns true if this time is equal to otherClock
        // Otherwise it returns false

        clockType(int hours, int minutes, int seconds);
        //Constructor with parameters
        //The time is set according to the parameters.
        // Postconditions: hr = hours; min = minutes. sec = seconds
        // The constructor checks whether the values of hours, minutes and seconds are valid.
        // If a value is invalid, the default value 0 is assigned.

        clockType();
        //Default constructor with parameters
        //The time is set to 00:00:00.
        // Postcondition: hr = 0; min = 0; sec = 0 
        // private: int hr stores the hours int min store the minutes int sec; store the seconds
        




    private:
        int hr; //stores the hours
        int min; //stores the minutes
        int sec; // stores the seconds


};