#User enter's weight in either Kg's or lbs 

weight = 0

    # input from user for weight then input for msrsys 
uinput_weight = int(input("Enter weight... "))
tot_weight = weight + uinput_weight

msrsys = str.lower(input("(k) for KG  or (l) for LBS... "))

if msrsys == "k":
    uinput_msrsys = str("KGs")
elif msrsys == "l":
    uinput_msrsys = str("LBS")
else: 
    print("Please enter 'k' for KG or 'l' for LBS")





#Conversion math is done by using the variable that stores the msrsys using an if statement
#weight is displayed 
print(tot_weight,  uinput_msrsys)