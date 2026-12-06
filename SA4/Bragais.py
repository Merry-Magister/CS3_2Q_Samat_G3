# coded by: Cai-Li Avrencel V. Bragais

import random
from Panganiban import Song
  
class Playlist:
  def __init__(self, name):
    self.name = name
    self.indivs = []
    self.detector = False
    
  def add(self):
    self.indivs.append(Song())
    print(f"Added to the playlist.")
    print(f"The playlist is currently composed of: {self.indivs}.")

  def count(self):
    print(f"There are {len(self.indivs)} songs in the playlist.")
    
  def getAll(self):
    print(f"The current playlist is currently composed of: {self.indivs}.")

  def getBy(self, propertyValue):
    self.detector = False
    for item in self.indivs:
        if item.title == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        elif item.artist == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        elif item.album == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        elif item.genre == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        elif item.release == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        else:
            print("Searching...")
    if self.detector != True:
        print("There is nothing in the playlist that has this property.")

  def removeBy(self, propertyValue):
    self.detector = False
    for item in self.indivs:
        if item.title == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        elif item.artist == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        elif item.album == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        elif item.genre == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        elif item.release == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        else:
            print("Searching...")
    if self.detector != True:
        print("There is nothing in the playlist that has this property.")

  def shuffle(self):
    print("Shuffling playlist...")
    random.shuffle(self.indivs)
    print(f"The order of the playlist is now: {self.indivs}")
