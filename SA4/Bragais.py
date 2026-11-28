# coded by: Cai-Li Avrencel V. Bragais

# this is a placeholder indiv class, 
# will update when someone makes a new file for this class
class Individual:
  def __init__(self, prop1="a", prop2="b", prop3="c"):
    self.prop1 = prop1; self.prop2 = prop2; self.prop3 = prop3

  def __str__(self):
    return f"{self.prop1}, {self.prop2}"
  
class Container:
  def __init__(self, name, ind1, ind2, ind3, propertyValue):
    self.name = name
    self.ind1 = ind1
    self.ind2 = ind2
    self.ind3 = ind3
    self.propertyValue = propertyValue
    
  def add(self):
    if self.ind1 == None:
      self.ind1 = Individual()
      print(f"Added a {self.ind1.prop3} with {self.ind1}.")
    elif self.ind2 == None:
      self.ind2 = Individual()
      print(f"Added a {self.ind2.prop3} with {self.ind2}.")
    elif self.ind3 == None:
      self.ind3 = Individual()
      print(f"Added a {self.ind3.prop3} with {self.ind3}.")
    else:
      print("There are no more slots for classes.")

  # setting up the next methods to work on tomorrow
  """
  def getBy(self, propertyValue):

  def getAll(self):

  def removeBy(self, propertyValue):

  def count(self):
  
  """


contain = Container("container", None, None, None)
