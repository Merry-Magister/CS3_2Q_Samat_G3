# coded by: Cai-Li Avrencel V. Bragais

# this is a placeholder indiv class, 
# will update when someone makes a new file for this class
class Individual:
  def __init__(self, prop1="a", prop2="b", prop3="c"):
    self.prop1 = prop1; self.prop2 = prop2; self.prop3 = prop3

  def __str__(self):
    return f"{self.prop1}, {self.prop2}"  # works in printing the object within a list
  def __repr__(self): 
    return f"{self.prop3}"
  
class Container:
  def __init__(self, name):
    self.name = name
    self.indivs = ["a"] 
    
  def add(self):
    self.indivs.append(Individual())
    print(f"Added to the container.")
    print(f"The current collection is: {self.indivs}.")

  def count(self):
    print(f"There are {len(self.indivs)} items.")
    
  # setting up the next methods to work on tomorrow
  """
  def getBy(self, propertyValue):

  def getAll(self):

  def removeBy(self, propertyValue):

  def count(self):
  
  """


contain = Container("container")
