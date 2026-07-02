broj1=int(input("vnesete go prviot broj"))
broj2=int(input("vnesete go prviot broj"))
plostina=broj1*broj2
perimetar=2*(broj1+broj2)
zbir=plostina+perimetar
print(f"plostinata={plostina}")
print(f"perimetarot={perimetar}")
print(f"zbirot={zbir}")

if zbir<=200:
    print("zbirot e pomal ili ednakov na 200")
else:
    print("zbirot e pogolem od 200")
    
      
      
