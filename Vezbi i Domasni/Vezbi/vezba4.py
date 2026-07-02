

 #for brojac in range(7): 
 #    broj=int(input("vnesete broj:"))
 #   zbir=0
 #   zbir=zbir+broj
 #   if broj % 2 == 0:
 #       print(f"{broj} e paren broj")
 #   else:
 #      print(f"{broj} e neparen broj") 

#for brojac in range(7): 
#   broj=int(input("vnesete broj:"))
#   if broj % 2 == 0:
#      print(f"{broj} e paren broj")
#  else:
#      print(f"{broj} e neparen broj")

lista = [1,4,6,"mirjana","jabolko","data",2,3,4, False]

#print(lista[6])
#print(lista[-3])
#print(lista[1:7])

lista.append("nov element")
lista.insert(5,333)
lista[5]="jabolko"
print(lista)