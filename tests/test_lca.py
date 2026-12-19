"""LCA ve hop sayısı testleri.

Çalıştırma:  python -m unittest discover -s tests -v
"""

import os
import random
import sys
import unittest
from collections import deque

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
sys.setrecursionlimit(100_000)

from node import Dugum                                   # noqa: E402
from topology import Agac, agac_uret, dengeli_agac, dengesiz_agac  # noqa: E402
from lca_path import lca_yol                             # noqa: E402
from lca_single import lca_tek_gecis                     # noqa: E402

YONTEMLER = [("A-yol", lca_yol), ("B-tek", lca_tek_gecis)]


def ders_ornegi_agaci():
    """Ağaç Veri Yapısı Alıştırmaları, Örnek 3'teki ağaç.

            A
          /   \\
         B     C
        /     / \\
       D     E   F
            /
           G
    """
    g = Dugum("G")
    e = Dugum("E", sol=g)
    c = Dugum("C", sol=e, sag=Dugum("F"))
    b = Dugum("B", sol=Dugum("D"))
    return Agac(Dugum("A", sol=b, sag=c), "ders-ornegi")


def bfs_mesafe(kok, u, v):
    """Bağımsız doğrulama: ağacı yönsüz graf yapıp BFS ile kenar sayısını bulur
    (Graph ders notundaki BFS en kısa kenar mesafesi)."""
    komsu = {}
    yigin = [kok]
    while yigin:
        d = yigin.pop()
        komsu.setdefault(d.anahtar, [])
        for c in (d.sol, d.sag):
            if c is not None:
                komsu[d.anahtar].append(c.anahtar)
                komsu.setdefault(c.anahtar, []).append(d.anahtar)
                yigin.append(c)
    uzaklik = {u: 0}
    kuyruk = deque([u])
    while kuyruk:
        x = kuyruk.popleft()
        for y in komsu[x]:
            if y not in uzaklik:
                uzaklik[y] = uzaklik[x] + 1
                kuyruk.append(y)
    return uzaklik[v]


class TestLCA(unittest.TestCase):

    def ikisi_de(self, agac, u, v, lca, hop):
        for ad, f in YONTEMLER:
            with self.subTest(yontem=ad, u=u, v=v):
                self.assertEqual(f(agac.kok, u, v)[:2], (lca, hop))

    # T-01 normal: aynı raftaki kardeş sunucular
    def test_01_kardes_sunucular(self):
        self.ikisi_de(dengeli_agac(8), "S1", "S2", "SW4", 2)

    # T-02 normal: kökün iki yanındaki sunucular
    def test_02_kokun_iki_yani(self):
        self.ikisi_de(dengeli_agac(8), "S1", "S8", "SW1", 6)   # 2*h, h=3

    # T-03 normal: ders notundaki ağaç, elle hesaplanan cevaplar
    def test_03_ders_ornegi(self):
        t = ders_ornegi_agaci()
        self.ikisi_de(t, "D", "G", "A", 5)
        self.ikisi_de(t, "G", "F", "C", 3)
        self.ikisi_de(t, "D", "B", "B", 1)

    # T-04 sınır: u = v
    def test_04_ayni_dugum(self):
        self.ikisi_de(dengeli_agac(8), "S5", "S5", "S5", 0)

    # T-05 sınır: biri diğerinin atası
    def test_05_ata_torun(self):
        self.ikisi_de(dengeli_agac(8), "SW2", "S3", "SW2", 2)
        self.ikisi_de(ders_ornegi_agaci(), "G", "C", "C", 2)

    # T-06 sınır: tek düğümlü ağaç
    def test_06_tek_dugum(self):
        t = dengeli_agac(1)
        self.assertEqual(t.dugum_sayisi, 1)
        self.ikisi_de(t, "S1", "S1", "S1", 0)

    # T-07 sınır: dengesiz ağaçta en derin iki yaprak (yükseklik 4095)
    def test_07_dengesiz_en_derin(self):
        t = dengesiz_agac(4096)
        self.assertEqual(t.yukseklik_ve_denge(), (4095, False))
        self.ikisi_de(t, "S4095", "S4096", "SW4095", 2)
        self.ikisi_de(t, "S1", "S4096", "SW1", 4096)

    # T-08 hatalı: ağaçta olmayan anahtar
    def test_08_olmayan_anahtar(self):
        t = dengeli_agac(8)
        for _, f in YONTEMLER:
            with self.assertRaises(KeyError):
                f(t.kok, "S1", "S99")
            with self.assertRaises(KeyError):
                f(t.kok, "YOK", "S1")

    # T-09 hatalı: boş ağaç
    def test_09_bos_agac(self):
        for _, f in YONTEMLER:
            with self.assertRaises(ValueError):
                f(None, "S1", "S2")

    # T-10 hatalı: tekrar eden anahtar ve geçersiz boyut reddedilir
    def test_10_gecersiz_kurulum(self):
        with self.assertRaises(ValueError):
            Agac(Dugum("SW1", Dugum("S1"), Dugum("S1")), "hatali")
        with self.assertRaises(ValueError):
            dengeli_agac(6)            # 2'nin kuvveti değil
        with self.assertRaises(ValueError):
            dengesiz_agac(0)

    # T-11 doğruluk: 3 topolojide 1000 rastgele sorgu, A = B = BFS
    def test_11_rastgele_capraz_kontrol(self):
        rnd = random.Random(42)
        for topo in ("dengeli", "dengesiz", "rastgele"):
            t = agac_uret(topo, 64, tohum=7)
            for _ in range(1000 // 3 + 1):
                u, v = rnd.sample(t.sunucular, 2)
                a = lca_yol(t.kok, u, v)[:2]
                b = lca_tek_gecis(t.kok, u, v)[:2]
                with self.subTest(topoloji=topo, u=u, v=v):
                    self.assertEqual(a, b)
                    self.assertEqual(a[1], bfs_mesafe(t.kok, u, v))

    # T-12 topoloji özellikleri: dengeli ağaç ders tanımına uyuyor mu?
    def test_12_topoloji_ozellikleri(self):
        t = dengeli_agac(1024)
        self.assertEqual(t.dugum_sayisi, 2047)
        self.assertEqual(t.yukseklik_ve_denge(), (10, True))
        self.assertEqual(len(t.sunucular), 1024)
        self.assertEqual(t.sunucular[:3], ["S1", "S2", "S3"])
        r = agac_uret("rastgele", 100, tohum=3)
        self.assertEqual(len(r.sunucular), 100)
        self.assertEqual(r.dugum_sayisi, 199)       # proper: 2n-1 düğüm

    # T-13 maliyet: tek geçiş hiçbir zaman yol çıkarmadan fazla düğüm ziyaret etmez
    def test_13_ziyaret_karsilastirma(self):
        rnd = random.Random(1)
        t = dengeli_agac(256)
        for _ in range(200):
            u, v = rnd.sample(t.sunucular, 2)
            za = lca_yol(t.kok, u, v)[2].ziyaret
            zb = lca_tek_gecis(t.kok, u, v)[2].ziyaret
            self.assertLessEqual(zb, za)
            self.assertLessEqual(zb, t.dugum_sayisi)


if __name__ == "__main__":
    unittest.main(verbosity=2)
