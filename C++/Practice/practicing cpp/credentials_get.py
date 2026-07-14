def main():
    def get_fname():
        fname = input("Enter your first name: ")
        return fname

    def lname():
        lname = input("Enter your last name: ")
        return lname

    def age():
        age = input("Enter your age: ")
        return age

    print(f"First Name: {get_fname()} \nLast Name: {lname()} \nAge: {age()}")

main()
