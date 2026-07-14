#men's barber
haircutprice = 100
#is customer male
customer_gender = str(input("Are you M or F? "))
#can customer afford haircut

#What is the gender of the customer
if customer_gender.lower() == "m":
#Displaying acknowledgment of male customer    
    print("You're the man")
#If customer is male, we proceed to price of haircut    
    customer_pocket = int(input("How much money do you want to spend on a haircut? "))    
#If statement to see if customer can afford haircut    
    if customer_pocket < haircutprice:
        print("You cant afford the haircut!")
    else:
        print("Please have a seat")
#If the customer is specifically female route them to the next door Salon        
elif customer_gender.lower() == "f":
    print("Try the salon next door.")
#if the customer is LBGTQA+ they have to decide if they're male or female or leave.    
else:
    print("We only offer male haircuts ")