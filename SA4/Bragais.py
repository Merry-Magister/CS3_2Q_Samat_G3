# coded by: Cai-Li Avrencel V. Bragais

# this is a placeholder indiv class, 
# will update when someone makes a new file for this class
class Individual:
  def __init__(self, prop1="a", prop2="b", prop3="c"):
    self.prop1 = prop1; self.prop2 = prop2; self.prop3 = prop3

  def __str__(self):
    return f"{self.prop1}, {self.prop2}" 
  def __repr__(self): # works in printing the object within a list
    return f"{self.prop3}"
  
class Container:
  def __init__(self, name):
    self.name = name
    self.indivs = []
    self.detector = False
    
  def add(self):
    self.indivs.append(Individual())
    print(f"Added to the container.")
    print(f"The current collection is: {self.indivs}.")

  def count(self):
    print(f"There are {len(self.indivs)} items.")
    
  def getAll(self):
    print(f"The current collection is: {self.indivs}.")

  def getBy(self, propertyValue): # runs without error, but doesn't detect value yet.
    self.detector = False
    for item in self.indivs:
        if getattr(item, item.prop1, False) == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        elif getattr(item, item.prop2, False) == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        elif getattr(item, item.prop3, False) == propertyValue:
            print(f"Found: {item}.")
            self.detector = True
        else:
            print("Searching...")
    if self.detector != True:
        print("There is nothing in the collection that has this property.")
        
    
  # setting up the next methods to work on tomorrow
  """
    def removeBy(self, propertyValue): 

  """


contain = Container("container")
