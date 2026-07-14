#This is the price of the house
house_price = int(1000000)

#Here we are getting input from the user to enter their credit score
input_credit_score = int(input("Enter credit score... "))

#Here im stating that if the credit score is higher than 500 it's considered good
if input_credit_score >= int(500):
    good_credit = True
else:
    good_credit = False
    
#Here im stating the different deposit amounts for good or bad credit
if good_credit:
    deposit = int(house_price * (10/100))
else:
    deposit = int(house_price * (20/100))

#Here im notifying the buyer of the deposit they qualify for
print("You will pay " + "R " + str(deposit) + " as a deposit.")