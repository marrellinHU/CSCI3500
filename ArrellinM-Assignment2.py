# CSCI 3500 Programming Seminar
# Michael Arrellin
# Assignment 2
class cat:
    def __init__(self, name, age, color):
        self.name = name
        self.age = age
        self.color = color
    
    def sleep(self):
        print(f"{self.name} decided to sleep.")

    def sneeze(self):
        print(f"{self.name} sneezed.")

    def identify(self):
        print(f"{self.name} is a {self.color} cat who is {self.age} years old. ")

nightmare = cat('Nightmare', 2, "black")
nightmare.sneeze()
nightmare.identify()
mousey = cat('Mousey', 9, "tortiseshell")
mousey.sleep()
mousey.identify()
