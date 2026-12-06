# coded by: Cai-Li Avrencel V. Bragais

import random

# this is a placeholder indiv class, 
# will update when someone makes a new file for this class
class Individual:
  def __init__(self, prop1="a", prop2="b", prop3="c"):
    self.prop1 = prop1; self.prop2 = prop2; self.prop3 = prop3

  def __str__(self):
    return f"{self.prop1}, {self.prop2}" 
    
  def __repr__(self): # works in printing the object within a list
    return self.__str__()
  
class Playlist:
  def __init__(self, name):
    self.name = name
    self.indivs = []
    self.detector = False
    
  def add(self):
    self.indivs.append(Individual())
    print(f"Added to the playlist.")
    print(f"The playlist is currently composed of: {self.indivs}.")

  def count(self):
    print(f"There are {len(self.indivs)} songs in the playlist.")
    
  def getAll(self):
    print(f"The current playlist is currently composed of: {self.indivs}.")

  def getBy(self, propertyValue):
    self.detector = False
    for item in self.indivs:
        if item.prop1 == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        elif item.prop2 == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        elif item.prop3 == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        else:
            print("Searching...")
    if self.detector != True:
        print("There is nothing in the playlist that has this property.")

  def removeBy(self, propertyValue):
    self.detector = False
    for item in self.indivs:
        if item.prop1 == propertyValue:
            self.indivs.remove(item)
            print(f"Removed {item}.")
            self.detector = True
        elif item.prop2 == propertyValue:
            self.indivs.remove(item)
            print(f"Removed {item}.")
            self.detector = True
        elif item.prop3 == propertyValue:
            self.indivs.remove(item)
            print(f"Removed {item}.")
            self.detector = True
        else:
            print("Searching...")
    if self.detector != True:
        print("There is nothing in the playlist that has this property.")

  def shuffle(self):
    print("Shuffling playlist...")
    random.shuffle(self.indivs)
    print(f"The order of the playlist is now: {self.indivs}")
