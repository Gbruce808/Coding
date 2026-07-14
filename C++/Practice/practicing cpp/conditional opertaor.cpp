#include <iostream>
using namespace std;

int main()  {

    bool check_age;
    bool check_weight;
    char age;

    cout << "Are you older than 18? y/n: "<< endl;
    cin >> age;
  
    check_age = (age == 'y') ? true : false;

    if (check_age){
        cout << "You are old enough" << endl;
    }
    else{
        cout << "You are not old enough" <<endl;
    }


//   if (check_age == 'y'){
//        cout << "You are old enough" << endl;
//        check_age = true;
        
//    } 
//    else if (check_age == 'n') {
//        cout << "You are not old enough" << endl;
//        check_age = false;
//    }



}