#include <iostream>
#include <vector>
#include <iomanip>
#include <string>

using namespace std;
int main() 
{
    // Constants based on Capitec Bank's savings account policy
    const double MONTHLY_ADMIN_FEE = 5.00;
    const double WITHDRAWAL_CHARGE = 22.50;
    const int FREE_WITHDRAWALS = 4;
    const double OVERDRAFT_PENALTY = 375.00;

    // Variables for user input
    string accountHolder;
    double balance;
    int numWithdrawals;
    bool hasOverdraft = false;
    vector<double> withdrawals;

    // --- INPUT SECTION ---
    cout << "=== Capitec Bank Monthly Charges Calculator ===\n";
    cout << "Enter account holder's name: ";
    getline(cin, accountHolder);

    cout << "Enter current balance (R): ";
    cin >> balance;

    cout << "Does the account have an overdraft facility? (1 = Yes, 0 = No): ";
    cin >> hasOverdraft;

    cout << "Enter number of withdrawals made this month: ";
    cin >> numWithdrawals;

    withdrawals.resize(numWithdrawals);
    cout << "\nEnter withdrawal amounts:\n";
    for (int i = 0; i < numWithdrawals; ++i) 
    {
        cout << "Withdrawal " << i + 1 << ": R";
        cin >> withdrawals[i];

        // Check for sufficient funds if no overdraft
        if (!hasOverdraft && withdrawals[i] > balance) 
        {
            cout << "Insufficient funds... Withdrawal cancelled.\n";
            withdrawals[i] = 0.0;
        } else {
            balance -= withdrawals[i];  // Deduct valid withdrawal amount
        }
    }

    // --- CHARGE CALCULATIONS ---
    double adminFee = MONTHLY_ADMIN_FEE;

    int chargeableWithdrawals = (numWithdrawals > FREE_WITHDRAWALS)
        ? numWithdrawals - FREE_WITHDRAWALS
        : 0;

    double withdrawalCharges = chargeableWithdrawals * WITHDRAWAL_CHARGE;
    double overdraftPenalty = (balance < 0) ? OVERDRAFT_PENALTY : 0;

    double totalCharges = adminFee + withdrawalCharges + overdraftPenalty;
    double finalBalance = balance - totalCharges;

    // --- OUTPUT SECTION ---
    cout << fixed << setprecision(2);
    cout << "\n=== Monthly Bank Charges Summary ===\n";
    cout << "Account Holder:       " << accountHolder << "\n";
    cout << "Initial Balance:      R" << setw(10) << (balance + totalCharges) << "\n";
    cout << "Withdrawals Made:     " << numWithdrawals << "\n";
    cout << "\n--- Charges Breakdown ---\n";
    cout << "Monthly Admin Fee:    R" << setw(10) << adminFee << "\n";
    cout << "Withdrawal Charges:   R" << setw(10) << withdrawalCharges << "\n";
    cout << "Overdraft Penalty:    R" << setw(10) << overdraftPenalty << "\n";
    cout << "----------------------------------\n";
    cout << "Total Charges:        R" << setw(10) << totalCharges << "\n";
    cout << "Final Balance:        R" << setw(10) << finalBalance << "\n";
    cout << "==================================\n";

    return 0;
}
