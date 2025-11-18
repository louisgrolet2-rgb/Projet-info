class Player:
    def __init__(self):
        self.pv = 100

    def est_vivant(self):
        return self.pv > 0

    def subir_degats(self, dmg):
        self.pv -= dmg
        print(f"Vous subissez {dmg} dégâts. PV restants : {self.pv}")

    def soigner(self, montant):
        self.pv += montant
        if self.pv > 100:
            self.pv = 100
