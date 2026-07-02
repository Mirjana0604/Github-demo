# ciklus za povtoruvanje so broenje
# ciklus za povtoruvanje so uslov

# for brojac in range(5): # range(n)->0,1,2,3,4,5, n-1
#    print("zdravo")
#    print(f"brojac:{brojac}")

zbir=0
for brojac in range(5):
    broj=int(input("vnesete broj:"))
    zbir=zbir + broj  # zbir += broj
print(f"zbirot na broevite koi gi vnesovte e: {zbir}")
