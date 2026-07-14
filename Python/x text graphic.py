line1 = str((" ") + ("x" * 6) + (" "))
line2 = str("x" + " " + ("x" * 4) + " " + "x")
line3 = str(("x"* 2) + " " + ("x" * 2) + " " + ("x" * 2))
line4 = str(("x" * 3) + (" " * 2) + ("x" * 3))

list = [line1, line2, line3, line4]

for line in list:
    print(list[0])
    print(list[1])
    print(list[2])
    print(list[3])
    print(list[3])
    print(list[2])
    print(list[1])
    print(list[0])
    break

#print(line1)
#print(line2)
#print(line3)
#print(line4)
#print(line4)
#print(line3)
#print(line2)
#print(line1)