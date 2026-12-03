tl = input("Kumbaraya eklenen TL miktarini giriniz: ")
doviz = input("Güncel döviz kurunu giriniz ")
tl_miktari = float(tl)
doviz_kuru = float(doviz)
doviz_karsiligi = tl_miktari / doviz_kuru
print(f"Eklenen {tl_miktari} TL'nin güncel kur üzerinden döviz karşiligi: {doviz_karsiligi:.2f}")