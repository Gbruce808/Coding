# NeoVerse AI City System

## README (User Guide I guess)

---

## 1. What this is

This program is a C++ console system that simulates a smart city controlled by AI. 
It was made to show how different data structures and algorithms can be used in a
real world type of situation.

The system does things like:

* login system for engineers
* storing city data
* processing events
* handling emergencies
* generating reports
* saving data into files

---

## 2. How to run it

You need a C++ compiler (like g++ or Visual Studio)

Steps:

1. Compile the code

```
g++ main.cpp -o system
```

2. Run it

```
./system
```

3. Enter login details when asked

After that the program will just run and show all the outputs in the console.

---

## 3. Login details (examples)

Some users you can use:

* Clint / cl!nT001
* Lesley / L35ley99
* Miya / M1y@#003
* Kimmy / K1mmy1994

The passwords are actually stored encrypted (reversed), but you just type them normally.

---

## 4. Files that get created

The program saves data into files so it doesnt lose everything.

Files used:

* engineers.dat → stores users
* events.dat → stores events
* city_logs.dat → stores logs
* city_logs.csv → exported logs (for reading easier)
* config.txt → basic settings

These files get created automatically when the program runs.

---

## 5. Containers I used

I used different STL containers depending on the situation:

* vector → for sensor data and engineers (fast access)
* list → for logs because it can grow easily
* queue → for normal events (first come first serve)
* stack → for emergencies (latest one first)
* map → to count how many times something happens

Each one was used based on what made the most sense.

---

## 6. Algorithms used

I used a few STL algorithms:

* sort() → to sort data
* find() → to search for events
* min_element() → to find lowest value
* max_element() → to find highest value
* count_if() → to count critical readings
* accumulate() → to calculate totals

These made the code shorter and easier instead of writing everything manually.

---

## 7. System features

Login system

* checks username and password
* uses vector and searching

City data

* stores sensor readings and logs
* allows adding and removing data

Event system

* queue handles normal events in order
* stack handles emergencies first

OOP design

* base class + derived classes
* each system behaves differently

Reports

* total events
* most common emergency
* average response time
* system load

File handling

* saves and loads data
* exports logs

---

## 8. Big-O stuff (performance)

I tried to keep things efficient:

* vector access is fast O(1)
* queue and stack operations are also fast
* sorting is O(n log n) which is good for bigger data
* searching is O(n) since it checks elements one by one

I didnt overcomplicate it but it still works well.

---

## 9. Notes

* Runs in console only
* Data saves between runs (if files exist)
* Not super advanced but shows the main ideas
* Some parts are simplified (like encryption)

---

## 10. End

Thats basically it.
If something breaks its probably small and can be fixed easily.
