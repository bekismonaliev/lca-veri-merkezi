"""İkili ağaç düğümü ve ziyaret sayacı.
"""


class Dugum:

    def __init__(self, anahtar, sol=None, sag=None):
        self.anahtar = anahtar
        self.sol = sol
        self.sag = sag

    def yaprak_mi(self):
        return self.sol is None and self.sag is None

    def __repr__(self):
        return f"Dugum({self.anahtar})"


class Sayac:
    def __init__(self):
        self.ziyaret = 0
        self.derinlik = 0
        self.max_derinlik = 0
        self.max_yol = 0

    def gir(self):
        self.ziyaret += 1
        self.derinlik += 1
        if self.derinlik > self.max_derinlik:
            self.max_derinlik = self.derinlik

    def cik(self):
        self.derinlik -= 1
