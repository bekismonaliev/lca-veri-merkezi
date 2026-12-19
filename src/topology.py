"""Veri merkezi topolojileri (ikili ağaç) üretimi.

Switch'ler iç düğümdür ve her birinin tam iki çocuğu vardır
(proper binary tree). Sunucular yapraktır.

  dengeli  : full binary tree, kuyruk (BFS / level order) ile kurulur.
  dengesiz : tarak/zincir biçimi; her switch'in solunda bir sunucu,
             sağında bir sonraki switch vardır (yükseklik ~ n).
  rastgele : yaprak kümesi her switch'te rastgele iki parçaya bölünür.
"""

import random
from collections import deque

from node import Dugum


class Agac:
    """Kök düğüm ve kurulum sırasında toplanan yardımcı bilgiler."""

    def __init__(self, kok, ad):
        self.kok = kok
        self.ad = ad
        self.sunucular = []   # soldan sağa yapraklar (inorder sırası)
        self.dugum_sayisi = 0
        self._dogrula()

    def _dogrula(self):
        """Anahtarların benzersiz olduğunu kontrol eder, yaprakları toplar.

        Özyineleme yerine açık yığın kullanılır (Graph notundaki iteratif DFS),
        böylece çok derin (dengesiz) ağaçlarda da çalışır.
        """
        if self.kok is None:
            return
        gorulen = set()
        yigin = [self.kok]
        while yigin:
            d = yigin.pop()
            if d.anahtar in gorulen:
                raise ValueError(f"Tekrar eden anahtar: {d.anahtar}")
            gorulen.add(d.anahtar)
            self.dugum_sayisi += 1
            if d.yaprak_mi():
                self.sunucular.append(d.anahtar)
            # sağ önce itilir ki sol önce çıksın -> yapraklar soldan sağa
            if d.sag is not None:
                yigin.append(d.sag)
            if d.sol is not None:
                yigin.append(d.sol)

    def yukseklik_ve_denge(self):
        """Ağacın yüksekliğini (kenar sayısı) ve dengeli olup olmadığını döndürür.

        Dengeli tanımı (ders notu): her düğümde |h_sol - h_sag| <= 1.
        İteratif postorder ile hesaplanır.
        """
        if self.kok is None:
            return -1, True
        h = {}
        dengeli = True
        yigin = [(self.kok, False)]
        while yigin:
            d, cocuklar_bitti = yigin.pop()
            if cocuklar_bitti:
                hs = h[id(d.sol)] if d.sol else -1
                hr = h[id(d.sag)] if d.sag else -1
                if abs(hs - hr) > 1:
                    dengeli = False
                h[id(d)] = 1 + max(hs, hr)
            else:
                yigin.append((d, True))
                if d.sag:
                    yigin.append((d.sag, False))
                if d.sol:
                    yigin.append((d.sol, False))
        return h[id(self.kok)], dengeli

    def raflar(self, raf_boyu=8):
        """Soldan sağa ardışık sunucuları raflara böler (fiziksel komşuluk)."""
        s = self.sunucular
        return [s[i:i + raf_boyu] for i in range(0, len(s), raf_boyu)
                if len(s[i:i + raf_boyu]) >= 2]


def dengeli_agac(sunucu_sayisi):
    """Full binary tree. sunucu_sayisi 2'nin kuvveti olmalıdır.

    Level order ile kurulur: kuyruktan bir ebeveyn çıkar, sıradaki iki
    düğüm onun sol ve sağ çocuğu olur.
    """
    n = sunucu_sayisi
    if n < 1 or n & (n - 1):
        raise ValueError("Dengeli ağaç için sunucu sayısı 2'nin kuvveti olmalı")
    switch_sayisi = n - 1
    dugumler = [Dugum(f"SW{i + 1}") for i in range(switch_sayisi)]
    dugumler += [Dugum(f"S{i + 1}") for i in range(n)]
    kok = dugumler[0]
    kuyruk = deque([kok])
    i = 1
    while i < len(dugumler):
        ebeveyn = kuyruk.popleft()
        ebeveyn.sol = dugumler[i]
        ebeveyn.sag = dugumler[i + 1]
        kuyruk.append(dugumler[i])
        kuyruk.append(dugumler[i + 1])
        i += 2
    return Agac(kok, "dengeli")


def dengesiz_agac(sunucu_sayisi):
    """Tarak (zincir) biçimli ağaç: yükseklik = sunucu_sayisi - 1."""
    n = sunucu_sayisi
    if n < 1:
        raise ValueError("Sunucu sayısı en az 1 olmalı")
    if n == 1:
        return Agac(Dugum("S1"), "dengesiz")
    kok = Dugum("SW1")
    sw = kok
    for i in range(1, n - 1):
        sw.sol = Dugum(f"S{i}")
        sw.sag = Dugum(f"SW{i + 1}")
        sw = sw.sag
    sw.sol = Dugum(f"S{n - 1}")
    sw.sag = Dugum(f"S{n}")
    return Agac(kok, "dengesiz")


def rastgele_agac(sunucu_sayisi, tohum=0):
    """Her switch'te yaprak kümesi rastgele iki boş olmayan parçaya bölünür."""
    n = sunucu_sayisi
    if n < 1:
        raise ValueError("Sunucu sayısı en az 1 olmalı")
    rnd = random.Random(tohum)
    sw_no = 0
    sunucu_no = 0

    def yeni(k):
        nonlocal sw_no, sunucu_no
        if k == 1:
            sunucu_no += 1
            return Dugum(f"S{sunucu_no}")
        sw_no += 1
        return Dugum(f"SW{sw_no}")

    kok = yeni(n)
    yigin = [(kok, n)]  # (düğüm, altındaki yaprak sayısı)
    while yigin:
        d, k = yigin.pop()
        if k == 1:
            continue
        sol_k = rnd.randint(1, k - 1)
        d.sol = yeni(sol_k)
        d.sag = yeni(k - sol_k)
        yigin.append((d.sag, k - sol_k))
        yigin.append((d.sol, sol_k))

    # Okunabilirlik için yeniden adlandır: switch'ler preorder sırasıyla,
    # sunucular soldan sağa S1, S2, ... olsun.
    sw, s = 0, 0
    yigin = [kok]
    while yigin:
        d = yigin.pop()
        if d.yaprak_mi():
            s += 1
            d.anahtar = f"S{s}"
        else:
            sw += 1
            d.anahtar = f"SW{sw}"
            yigin.append(d.sag)
            yigin.append(d.sol)
    return Agac(kok, "rastgele")


def agac_uret(topoloji, sunucu_sayisi, tohum=0):
    if topoloji == "dengeli":
        return dengeli_agac(sunucu_sayisi)
    if topoloji == "dengesiz":
        return dengesiz_agac(sunucu_sayisi)
    if topoloji == "rastgele":
        return rastgele_agac(sunucu_sayisi, tohum)
    raise ValueError(f"Bilinmeyen topoloji: {topoloji}")


def agac_ciz(agac, en_fazla=40):
    """Küçük ağaçları yan yatmış biçimde metin olarak çizer (sağ üstte)."""
    satirlar = []

    def gez(d, girinti):
        if d is None or len(satirlar) >= en_fazla:
            return
        gez(d.sag, girinti + 1)
        satirlar.append("      " * girinti + str(d.anahtar))
        gez(d.sol, girinti + 1)

    gez(agac.kok, 0)
    return "\n".join(satirlar)
