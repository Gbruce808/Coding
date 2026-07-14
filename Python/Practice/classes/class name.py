# # Experiment learning
 
# class Person:
#     def __init__(self):
#         self.name = 'Godfrey'
#         self.surname = 'Bruce'
# p1 = Person()
# person1 = p1.name + ' ' + p1.surname
# print(person1)

# real world application 
class Person:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

    def age(self):
        self.age = 34
        return self.age


p1 = Person('Godfrey', 'Bruce')



print(p1.name, p1.surname, p1.age())
        