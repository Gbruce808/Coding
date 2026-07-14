#include <iostream>
#include <cmath>
#include <cstdlib>
#include <ctime>

using namespace std;

// creating function Prototypes
double evaluate_expression(double A, double B, double C, double D, double x);
void computeStats(double* arr, int size, double& mean, double& stddev, double& posSum, double& negSum);
void transformArray(double* arr, int size, double (*func)(double));
double recursiveSum(double* arr, int size);
void swapArrays(double**arr1, double** arr2);


//Transform functions
double squareRoot(double x) { return (x > 0) ? sqrt(x) : x;}
double logarithm(double x) { return (x > 0) ? log(x) : x; }
double inverse(double x) { return (x != 0) ? 1.0 / x : x; }


// Main function

int main()  {

    srand(static_cast<unsigned>(time(0)));

    int n;
    cout << "Enter number of expressions (n): ";
    cin >> n;


    // Dynamically allocate the array for expression values
    double* expressions = new double[n];
    double* p = expressions;

    cout << "\nGenerated expressions and values: \n";

    //Populate array with f(x) values for x = -10 to (n - 11)
    for (int i = 0; i < n; ++i) 
    {
        double A = rand() % 101 - 50;
        double B = rand() % 101 - 50;
        double C = rand() % 101 - 50;
        double D = rand() % 101 - 50;
        double x = -10 + i; // x from -10 to (n-11)

        *p = evaluate_expression(A, B, C, D, x);
        cout << "f(" << x << ") = " << *p << "   [A=" << A << ", B=" << B << ", C=" << C << ", D=" << D << "]\n";
        p++;
    

    }

    //reset pointer
    p = expressions; 

    // Compute statistics
    double mean, stddev, posSum, negSum;
    computeStats(p, n, mean, stddev, posSum, negSum);

    cout << "\n--- Statistics ---\n";
    cout << "Mean: " << mean << endl;
    cout << "Standard Deviation: " << stddev << endl;
    cout << "Sum of positive values: " << posSum << endl;
    cout << "Sum of negative values: " << negSum << endl;


    // Transform options
    cout << "\nChoose transformation:\n";
    cout << "1. Square root\n2. Logarithm\n3. Inverse\nChoice: ";
    int choice;
    cin >> choice;

    double (*transformFunc)(double) = nullptr;
    if (choice == 1) transformFunc = squareRoot;
    else if (choice == 2) transformFunc = logarithm;
    else if (choice == 3) transformFunc = inverse;
    else {
        cout << "Invalid choice. Skipping transformation.\n";
    }

    if (transformFunc != nullptr) 
    {
        transformArray(p, n, transformFunc);
        cout << "\nTransformed array values:\n";
        for (int i = 0; i < n; ++i)
            cout << *(p + i) << " ";
        cout << endl;
    }

    // Recursive sum
    double sum = recursiveSum(p, n);
    cout << "\nRecursive sum of all elements: " << sum << endl;

    // Demonstrate array swap
    double* anotherArray = new double[n];
    for (int i = 0; i < n; ++i)
        *(anotherArray + i) = i + 1;

    cout << "\nSwapping with another array...\n";
    swapArrays(&p, &anotherArray);

    cout << "First array after swap:\n";
    for (int i = 0; i < n; ++i)
        cout << *(p + i) << " ";
    cout << endl;

    // Deallocate all memory
    delete[] p;
    delete[] anotherArray;

    cout << "\nAll memory deallocated successfully.\n";

    return 0;
}

// Function to evaluate f(x)
double evaluate_expression(double A, double B, double C, double D, double x) 
{
    return A * x * x + B * sin(C * x) + D;
}

// Compute statistics without array indexing
void computeStats(double* arr, int size, double& mean, double& stddev, double& posSum, double& negSum) 
{
    double* p = arr;
    double sum = 0.0;
    posSum = 0.0;
    negSum = 0.0;

    for (int i = 0; i < size; ++i) 
    {
        double val = *(p + i);
        sum += val;
        if (val > 0) posSum += val;
        else if (val < 0) negSum += val;
    }

    mean = sum / size;

    double variance = 0.0;
    for (int i = 0; i < size; ++i)
        variance += pow(*(p + i) - mean, 2);

    stddev = sqrt(variance / size);
}

// transform using function pointer
void transformArray(double* arr, int size, double (*func)(double)) {
    double* p = arr;
    for (int i = 0; i < size; ++i) 
    {
        *p = func(*p);
        p++;
    }
}

// Recursive sum using pointer arithmetic 
double recursiveSum(double* arr, int size) 
{
    if (size == 0)
        return 0;
    return *arr + recursiveSum(arr + 1, size - 1);
}

// Swap two dynamically allocated arrays using pointer-to-pointer
void swapArrays(double** arr1, double** arr2) 
{
    double* temp = *arr1;
    *arr1 = *arr2;
    *arr2 = temp;
}