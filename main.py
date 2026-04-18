# misol22



class Dokon:
    def __init__(self, nomi, manzil, mahsulot_nomi, narx):
        self.nomi = nomi
        self.manzil = manzil
        self.mahsulot_nomi = mahsulot_nomi
        self.narx = narx

    def sell(self, quantity):
        return self.narx * quantity

    def change_price(self, new_price):
        self.narx = new_price

