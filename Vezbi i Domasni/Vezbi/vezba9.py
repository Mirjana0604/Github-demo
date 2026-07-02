dictionary = {}

broj1 = int(input("Vnesi go prviot broj: "))
broj2 = int(input("Vnesi go vtoriot broj: "))

dictionary["broj1"] = broj1
dictionary["broj2"] = broj2

dictionary ["zbir"] = broj1 + broj2
dictionary["razlika"] = broj1 - broj2
dictionary["proizvod"] = broj1 * broj2
dictionary["kolicnik"] = broj1 / broj2
     
print("zbir:", dictionary["zbir"])
print("razlika:", dictionary["razlika"])
print("proizvod:", dictionary["proizvod"])
print("kolicnik:", dictionary["kolicnik"])