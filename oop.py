e = 1

class animal:

  def __init__(self, type, age, poop, eat):
    self.type = type
    self.age = age
    self.poop = poop
    self.eat = eat

class human:

  def __init__(self, type, age):
    self.type = type
    self.age = age

  def eat(self):
   print("you were eating")
   e = +1




human1 = human("man", 24)
human2 = human("woman", 25)

print(human1.age)
print(e)
