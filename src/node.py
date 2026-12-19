"""İkili ağaç düğümü ve ziyaret sayacı.

Ders notundaki (Ağaçlar-1) bstNodeC sınıfının karşılığıdır:
her düğümde bir anahtar ve sol/sağ çocuk işaretçisi vardır.
Bu projede ağaç bir BST DEĞİLDİR; anahtarlar sadece benzersizdir.
"""


class Dugum:
    """Switch (iç düğüm) veya sunucu (yaprak)."""

    def __init__(self, anahtar, sol=None, sag=None):
        self.anahtar = anahtar
        self.sol = sol
        self.sag = sag

    def yaprak_mi(self):
        return self.sol is None and self.sag is None

    def __repr__(self):
        return f"Dugum({self.anahtar})"


class Sayac:
    """Algoritmanın maliyetini ölçmek için kullanılan sayaçlar.

    ziyaret        : fonksiyonun boş olmayan bir düğüme kaç kez girdiği
    derinlik       : o anki özyineleme derinliği
    max_derinlik   : ulaşılan en büyük özyineleme derinliği (çağrı yığını)
    max_yol        : Yöntem A'da tutulan en uzun yol listesi
    """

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
