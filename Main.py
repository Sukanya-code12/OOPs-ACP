class German_Shepard:
    species="Dog"
def __init__(self,name,age):
    self.name=name
    self.age=age
German= German_Shepard("German",10)
Cookie= German_Shepard("Cookie",15)
print("German is a {}".format(German.species))
print("Cookie is a {}".format(Cookie.species))
print("{} is {} years old".format(German.name, German.age))
print("{} is {} years old".format(Cookie.name, Cookie.age)) 