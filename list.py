#list türünde listeler
gunler=["Pazartesi","Salı","Çarşamba","Perşembe"]
print(gunler)
print(gunler[0])
gunler.insert(0,"Pazar")
print(gunler)
gunler.append("Cuma")
print(gunler)
gunler.pop(-1)
print(gunler)
gunler.remove("Çarşamba")
print(gunler)
gunler.sort(reverse=True)
print(gunler)
#gunler.clear()
#print(gunler)
days=gunler.copy()
print(days)
print(gunler.count("Pazar"))

#tuple listeler ( )
kullanicilar=("fikret","alp","deniz","sude")
print(kullanicilar[0])
print(kullanicilar.count("Deniz"))

#sözlük dictionary
ulkeler={"Türkiye":"Ankara","Japonya":"Tokyo"}
print(ulkeler["Türkiye"])
print(ulkeler.get("Japonya"))
ulkeler.update({"Japonya","Osaka"})
print(ulkeler)
ulkeler.pop()