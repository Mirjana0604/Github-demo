korisnik = {
    "ime": "Vladimir",
    "prezime": "Veljanovski",
    "godina_ragjanje": 1999
}

tekovnagodina=int(input("vnesi tekovnagodina"))
vozrast = tekovnagodina - korisnik["godina_ragjanje"]

if vozrast >= 18:
    korisnik["dali_polnoleten"] = "da"
else:
    korisnik["dali_polnoleten"] = "ne"

print(korisnik)
