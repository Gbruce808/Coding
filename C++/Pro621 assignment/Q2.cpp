#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>

using namespace std;

struct Resource 
{
    int resourceID;
    string resourceName;
    int quantity;
    double unitPrice;
    string location;
};

const int MAX_RESOURCES = 100;
Resource resources[MAX_RESOURCES];
int resourceCount = 0;
string filename = "resources.txt";

// Creating Function Prototypes 

void loadResources();
void saveResources();
void addResource();
void updateResource();
void deleteResource();
void searchResource();
void displayResources();


// Main function
int main()  
{
    int choice;

    loadResources();

    do  
    {
        cout << "\n=== Disaster Relief Resource Management System ===\n";
        cout << "1. Add Resource \n";
        cout << "2. Update Resource\n";
        cout << "3. Delete Resource \n";
        cout << "4. Search Resource \n";
        cout << "5. Display All Resources\n";
        cout << "0. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;
        cin.ignore();
    
        switch (choice) {
            case 1: addResource(); break;
            case 2: updateResource(); break;
            case 3: deleteResource(); break;
            case 4: searchResource(); break;
            case 5: displayResources(); break;
            case 0: cout << "Exiting Program...\n";break;
            default: cout << "Invalid choice. Try Again.\n";
        }
    }

    while (choice != 0 );

    return 0;

}

// Load the resources by defining loadResources fucntion
void loadResources() 
{
    ifstream file(filename);

    if (!file)
    {
        cout << "No existign file found. A new one wil be created. \n";
        return;
    }

    resourceCount = 0;
    
    while (file >> resources[resourceCount].resourceID) 
    {
        file.ignore();
        getline(file, resources[resourceCount].resourceName);
        file >> resources[resourceCount].quantity;
        file >> resources[resourceCount].unitPrice;
        file.ignore();
        getline(file, resources[resourceCount].location);
        resourceCount++;
    }
    file.close();


}

// Save array data back to file

void saveResources()
{
    ofstream file(filename);
    for(int i = 0; i < resourceCount; i++)
    {
        file << resources[i].resourceID << "\n"
             << resources[i].resourceName << "\n"
             << resources[i].quantity <<"\n"
             << resources[i].unitPrice << "\n"
             << resources[i].location << "\n";
    }
    file.close();
}

// Add a new resource

void addResource() 
{ 
    if (resourceCount >= MAX_RESOURCES)
    {
        cout << "Storage full. Cannot add more resources.\n";
        return;
    }
    
    Resource r;
    cout << "Enter Resource ID: ";
    cin >> r.resourceID;
    cin.ignore();
    cout << "Enter Resource Name: ";
    getline(cin, r.resourceName);
    cout << "Enter Quantity: ";
    cin >> r.quantity;
    cout << "Enter Unit Price: ";
    cin >> r.unitPrice;
    cin.ignore();
    cout << "Enter Location: ";
    getline(cin, r.location);

    resources[resourceCount++] = r;
    saveResources();
    
    cout << "Resources added successfully! \n";

}

// Update an existing resource

void updateResource()
{
    int id;
    cout << "Enter resource ID to update: ";
    cin >> id;

    for (int i = 0; i <resourceCount; i++)
    {
        if(resources[i].resourceID == id)
        {
            cout << "Enter new details: \n";
            cin.ignore();
            cout << "Resource Name: ";
            getline(cin, resources[i].resourceName);
            cout << "Quantity: ";
            cin >> resources[i].quantity;
            cout << "Unit Price: ";
            cin >> resources[i].unitPrice;
            cin.ignore();
            cout << "Location: ";
            getline(cin, resources[i].location);

            saveResources();
            cout << "Resources updated successfully: \n";
            return;
        }
    }
    cout << "Resources not found. \n";
}

// Delete resource

void deleteResource()
{
    int id;
    cout << "Enter Resource ID to delete: ";
    cin >> id;

    for (int i = 0; i < resourceCount; i++)
    {
        if (resources[i].resourceID == id)
        {
            for(int j = i; j < resourceCount - 1; j++)
            {
                resources[j] = resources[j+1];
            }
            resourceCount--;
            saveResources();
            cout << "Resource deleted successfully!\n";
            return;
        }
    }
    cout << "Resource not found. \n";
}

// Search for a resource
void searchResource()
{
    int id;
    cout  << "Enter Resource ID to search: ";
    cin >> id;

    for(int i = 0; i < resourceCount; i++)
    {
        if(resources[i].resourceID == id)
        {
            cout << "\n--- Resource found ---\n";
            cout << "ID: " << resources[i].resourceID << "\n";
            cout << "Name: " << resources[i].resourceName << "\n";
            cout << "Quantity: " << resources[i].quantity<<  "\n";
            cout << "Unit Price: " << resources[i].unitPrice << "\n";
            cout << "Location: " << resources[i].location << "\n";
            return;
        }
    }
    cout << "Resource not found. \n";
}

// Display all resources
void displayResources() 
{
    if(resourceCount == 0)
    {
        cout << "No resources available. \n";
        return;
    }

    cout << "\n--- Resource List ---\n";
    cout << left 
         << setw(10) << "ID" 
         << setw(20) << "Name"
         << setw(10) << "Qty"
         << setw(12) << "Unit Price" 
         << setw(15) << "Location" << "\n";
    cout << "---------------------------------------------------------\n";

    for(int i = 0; i < resourceCount; i++)
    {
        cout << left 
            << setw(10) << resources[i].resourceID
            << setw(20) << resources[i].resourceName
            << setw(10) << resources[i].quantity
            << setw(12) << resources[i].unitPrice
            << setw(15) << resources[i].location << "\n";
    }
}