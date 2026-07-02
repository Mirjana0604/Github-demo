agol1 = int(input("vnesi go prviot agol"))
agol2 = int(input("vnesi go vtoriot agol"))
agol3 = int(input("vnesi go tretiot agol"))
zbir = agol1 + agol2 + agol3

if zbir == 180 and agol1 > 0 and agol2 > 0 and agol3 > 0:
    print("moze da se se formira triagolnik")
else:
    print("ne moze da se se formira triagolnik")