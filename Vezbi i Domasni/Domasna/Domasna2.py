tekovnagodina=int(input("vnesi tekovnagodina"))
godinanaragjanje=int(input("vnesi godinanaraganje"))
vozrast=tekovnagodina-godinanaragjanje
print(f"vozrast={vozrast}")
if vozrast<18:
    print("maloleten")
else:
    print("polnoleten")
