"""Yöntem B: Tek geçişli (postorder) LCA ve mesafe.

Ağaç bir kez dolaşılır. Her düğüm, alt ağacında u ve v'den kaçının
bulunduğunu (0, 1 veya 2) döndürür:
  - önce sol ve sağ alt ağaç dolaşılır (postorder),
  - sonra düğümün kendisi u veya v ise sayıya eklenir,
  - sayı ilk kez 2 olan düğüm en alttaki ortak atadır (LCA).
Aynı geçişte derinlikler de taşınır; u ve v'nin derinliği bulunduğu an
kaydedilir. İki düğüm de bulunduktan sonra yeni düğümlere inilmez
(erken bitiş); geri dönüş yolunda sayımlar LCA'yı belirler.

hop = derinlik(u) + derinlik(v) - 2 * derinlik(LCA)

Zaman: O(n) (ağaç en fazla bir kez dolaşılır)
Ek bellek: O(h) (sadece özyineleme yığını)
"""

from node import Sayac


class _Durum:
    def __init__(self, u, v):
        self.u = u
        self.v = v
        self.derinlik_u = None
        self.derinlik_v = None
        self.lca = None
        self.derinlik_lca = None


def _ikisi_bulundu(durum):
    return durum.derinlik_u is not None and durum.derinlik_v is not None


def _gez(dugum, derinlik, durum, sayac):
    if dugum is None:
        return 0
    if _ikisi_bulundu(durum):      # iki düğüm de bulundu: erken bitiş,
        return 0                   # kalan düğümlerde u/v olamaz
    sayac.gir()

    bulunan = 0
    if dugum.anahtar == durum.u:
        durum.derinlik_u = derinlik
        bulunan += 1
    if dugum.anahtar == durum.v:
        durum.derinlik_v = derinlik
        bulunan += 1

    bulunan += _gez(dugum.sol, derinlik + 1, durum, sayac)
    bulunan += _gez(dugum.sag, derinlik + 1, durum, sayac)

    # Postorder adımı: alt ağaçlar bitti, düğümün kendisine karar ver.
    if bulunan == 2 and durum.lca is None:
        durum.lca = dugum
        durum.derinlik_lca = derinlik
    sayac.cik()
    return bulunan


def lca_tek_gecis(kok, u, v, sayac=None):
    """(LCA anahtarı, hop sayısı, sayaç) döndürür."""
    if sayac is None:
        sayac = Sayac()
    if kok is None:
        raise ValueError("Ağaç boş")
    durum = _Durum(u, v)
    _gez(kok, 0, durum, sayac)
    if durum.derinlik_u is None:
        raise KeyError(f"Sunucu/switch bulunamadı: {u}")
    if durum.derinlik_v is None:
        raise KeyError(f"Sunucu/switch bulunamadı: {v}")
    hop = durum.derinlik_u + durum.derinlik_v - 2 * durum.derinlik_lca
    return durum.lca.anahtar, hop, sayac
