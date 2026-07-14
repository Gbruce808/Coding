#include <iostream>
#include <iomanip>
#include <string>

using namespace std;

// BASE CLASS

class Book
{
    protected:
    static int nextID;  // auto generated unique id
    int bookID;
    string title;
    string author;
    string publisher;
    string ISBN;


    public:

    // Constructor

    Book() 
    {
        bookID = nextID++;
    }

    // Function to get book details
    void getBookInfo()
    {
        cin.ignore();
        cout << "Enter Book Title: ";
        getline(cin, title);
        cout << "Enter Author: ";
        getline(cin, author);
        cout << "Enter Publisher: ";
        getline(cin, publisher);
        cout << "Enter ISBN: ";
        getline(cin, ISBN);
    }

    // Fucntion to display book details
    void displayBookInfo()
    const {
        cout << left 
             << setw(5) << bookID
             << setw(25) << title
             << setw(20) << author
             << setw(20) << publisher
             << setw(15) << ISBN;
    }

    int getBookID() const 
    {return bookID; }
};

// Initialize static variable
int Book::nextID = 1001;


// ________________DERIVED CLASS__________________

class LibraryBook:
    public Book
    {
        private: 
            bool isAvailable;
            int daysBorrowed;

        public:
            // COnstructor
            LibraryBook()
            {
                isAvailable = true;
                daysBorrowed = 0;
            }

            // Fucntions to get or update status
            void getStatus()
            {
                int choice;
                cout << "\nBookID " << bookID << " (" << title << ")";
                cout << "\n1. Borrow Book \n2. Return Book\n3. Check Status\nEnter Choice: ";
                cin >> choice;

                switch(choice)
                {
                    case 1:
                        if (isAvailable)
                        {
                            isAvailable = false;
                            cout << "Enter number of days you plan to borrow: ";
                            cin >> daysBorrowed;
                            cout << "Sorry, the book is already borrowed. \n";
                        }
                        break;
                    case 2:
                        if(isAvailable)
                        {
                            int actualDays;
                            cout << "Enter actual number of days borrowed: ";
                            cin >> actualDays;
                            calculateFine(actualDays);
                            isAvailable = true;
                            daysBorrowed = 0;
                        } else
                        {
                            cout << "This book was not borrowed. \n";
                        }
                        break;
                    case 3: 
                        cout << "Status: " << (isAvailable ? "Available" : "Borrowed") << "\n";
                        break;
                    default:
                        cout << "Invalid choice.\n";
                }
        }
            void calculateFine(int actualDays) 
            {
                const double fineRate = 2.50; //per day overdue
                if (actualDays > daysBorrowed)
                {
                    int overdueDays = actualDays - daysBorrowed;
                    double fine = overdueDays * fineRate;
                    cout << "Overdue by " << overdueDays << "days.\n";
                    cout << "Fine: R" << fixed << setprecision(2) << fine << "\n";
                } else
                {
                    cout<< "No fine. Thank you for returning on time!\n";
                }
            }

            // Display with status
            void displayFullInfo()
            const
            {
                displayBookInfo();
                cout << setw(12) << (isAvailable ? "Available" : "Borrowed") << "\n";
            }
};

// Main Function

int main()
{
    LibraryBook books[10];
    int bookCount = 0;
    int choice;

    do
    {
        cout << "\n=== Library Management System ===\n";
        cout << "1. Add New Book\n";
        cout << "2. Display All Books\n";
        cout << "3. Update Book Status\n";
        cout << "0. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;

        switch (choice)
        {
            case 1:
                if(bookCount < 10)
                {
                    books[bookCount].getBookInfo();
                    bookCount++;
                    cout << "Book added successfully!\n";
                } else
                {
                    cout << "Storage full (10 books max).\n";
                }
                break;

            case 2:
                if(bookCount == 0)
                    cout << "No books available. \n";
                else
                {
                    cout << left
                        << setw(5) << "ID"
                        << setw(25) << "Title"
                        << setw(20) << "Author"
                        << setw(20) << "Publisher"
                        << setw(15) << "ISBN"
                        << setw(12) << "Status" << "\n";
                    cout << string(100, '-') << "\n";
                    for (int i = 0; i < bookCount; i++)
                    books[i].displayFullInfo();
                }
                break;

            case 3:
                if (bookCount == 0)
                {
                    cout << "No books to update. \n";
                    break;
                }
                int id;
                cout << "Enter Book ID: ";
                cin >> id;
                for (int i = 0; i < bookCount; i++)
                {
                    if (books[i].getBookID() == id)
                    {
                        books[i].getStatus();
                        goto found;
                    }
                }
                cout << "Book not Found. \n";
                found:
                break;

            case 0:
                cout << "Exiting Program...\n";
                break;

            default:
                cout << "Invalid choice. Try again.\n";
        }
        } while (choice != 0);

    return 0;
}

    
