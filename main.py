class Osimlik:
    def __init__(self, nom, turi):
        self.nom = nom
        self.turi = turi

class Bog:
    def __init__(self, nomi):
        self.nomi = nomi
        self.osimliklar = []
    
    def osimlik_qosh(self, osimlik):
        self.osimliklar.append(osimlik)
        print(f"🌱 {osimlik.nom} qo‘shildi.")
    
    def tur_osimliklari(self, turi):
        result = [o for o in self.osimliklar if o.turi.lower() == turi.lower()]
        print(f"\n🌿 {turi} turidagi o‘simliklar:")
        for o in result:
            print(f"• {o.nom}")
        return result

# Test
bog = Bog("Shoh Bog‘i")
bog.osimlik_qosh(Osimlik("Atirgul", "Gul"))
bog.osimlik_qosh(Osimlik("Olma", "Daraxt"))
bog.osimlik_qosh(Osimlik("Lola", "Gul"))
bog.tur_osimliklari("Gul")
