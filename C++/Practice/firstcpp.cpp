#include <vector>
#include <iostream>
#include <string>
using namespace std;


// Getter functions
string getuser_hi()
{
    string user_hi;
    getline(cin, user_hi);
    return user_hi;
}

string getuser_howsit()
{
    string user_howsit;
    getline(cin, user_howsit);
    return user_howsit;
}

string getuser_bye()
{
    string user_bye;
    getline(cin, user_bye);
    return user_bye;
}

// void functions
void sayhi()
{
    cout << "Hi there! " << endl;
}    

void sayhowsit()
{
    cout << "HowZit!?" << endl;
}

void saybye()
{
    cout << "Leka man, Check you laters!" << endl;
}


int main()
{
    vector<string> names = {"Godfrey", "Wade", "Wyatt"};
    long long cap = names.capacity();
    cout << "Names capacity: " << cap << endl;

    return 0;
}