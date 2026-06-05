class Student:
    pass

# objects
amrit = Student()
amrit.name = "Amrit"
amrit.age = 19
amrit.course = "B.Tech"
amrit.is_active = False

basanta = Student()
basanta.name = "Basanta"
basanta.age = 20
basanta.course = "BCA"
basanta.is_active = False

print(amrit.name)
print(amrit.age)
print(amrit.course)
print(amrit.is_active)

print(basanta.name)
print(basanta.age)
print(basanta.course)
print(basanta.is_active)

print(basanta.name + " and " + amrit.name)



