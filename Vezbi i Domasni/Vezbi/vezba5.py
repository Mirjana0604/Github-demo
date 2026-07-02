
#lista = []
#brojnaelementi = int(input("kolku elementi ke bidat?"))
#for element in range(brojnaelementi):
#    element = input(f"vnesi element: ")
#    lista.append(element)
#print( lista)


parni = []
neparni = []
for broj in range(10):
    broj = int(input(f"vnesi broj : "))
    if broj % 2 == 0:
        parni.append(broj)
    else:
        neparni.append(broj)
print("parni broevi:", parni)
print("neparni broevi:", neparni)