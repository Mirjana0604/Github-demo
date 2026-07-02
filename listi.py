# list, tuple, set, dictionary

lista = [1,2,3,4, "python", "ovosje", "ponedelnil", True, 3.14]

#print(lista)
print(lista[4])
print(lista[-1])
print(lista[4:7])

# listi.append("nov element")
# listi.insert(2.333)
# listi[5] = "Jabolki"

#listi.remove("ponedelnil")
#lista.pop(4) # brise konkreten index\
#listi.pop()
#listi.clear()
#print(listi)

listabroevi={1,2,3,4,5}
for broj in listabroevi:
    dupliranbroj= broj * 2
    if dupliranbroj % 2 == 0:
         print(f"brojot {broj}e paren broj")
    else:
         print(f"brojot{broj} e neparen broj")
         
