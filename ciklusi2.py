#zbir=0
#brnapovtoruvanja = int(input("kolku pati sakate da se izvrsi ciklusot:"))
#for brojac in range(brnapovtoruvanja):
#    broj = int(input("vnesete broj:"))
#   zbir = zbir + broj  # zbir+= broj
#print(f"zbirot na broevite koi gi vnesovte e:{zbir}")

while True:
    broj = int(input("vnesete paren broj:"))

    novbroj = input("dali sakate da vnesete nov broj:(DA/NE)")
    if novbroj.upper =="NE":
        break

    if broj % 2!=0:
        print("vnesovte ne paren broj")
        break

    if broj > 100:
        print("vnesovte broj poglem od 100")
        break