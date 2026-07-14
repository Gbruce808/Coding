#include <iostream>
using namespace std;




class clockType {
    public: 

        void setTime(int hours, int minutes, int seconds){

            if (0 <= hours && hours < 24)
                hr = hours;
            if (0 <= minutes && minutes < 60)
                min = minutes;
            else min = 0;
            if (0 <= seconds && seconds <60)
                sec = seconds;
            else sec = 0;
        }

        void getTime(int& hours, int& minutes, int&seconds) const {

            hours = hr;
            minutes = min;
            seconds = sec;
        }

        void printTime() const {

            if (hr < 10) cout << "0";
            cout << hr << ":";

            if (min < 10) cout << "0";
            cout << min << ":";

            if (sec < 10) cout << "0";
            cout << sec;
        }

        void incrementHours(){

            hr++; if (hr > 23) hr = 0;
        }

        void incrementMinutes(){

            min++; if (min > 59){
                min = 0;
                incrementHours();
            }
        }

        void incremenSeconds(){

            sec++;
            if (sec > 59){
                sec = 0;
                incrementMinutes();
            }

        }
        bool equalTime(const clockType& otherClock) const{
            
            return (hr == otherClock.hr && min == otherClock.min && sec == otherClock.sec);
        };

        clockType(int hours, int minutes, int seconds){};
        clockType(){};
       

    private:
        int hr; //stores the hours
        int min; //stores the minutes
        int sec; // stores the seconds


};

