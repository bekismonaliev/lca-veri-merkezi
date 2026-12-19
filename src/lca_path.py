"""Yöntem A: Kökten yol çıkarma ile LCA ve mesafe.

1) Kökten u'ya giden yol preorder dolaşma ile bulunur (geri izlemeli DFS).
2) Aynısı v için yapılır.
3) İki yol baştan karşılaştırılır; son ortak düğüm LCA'dır.
4) hop = len(yol_u) + len(yol_v) - 2 * ortak_uzunluk

Zaman: O(n) (ağaç en kötü iki kez dolaşılır)
Ek bellek: O(h) (iki yol listesi + özyineleme yığını)
"""

from node import Sayac


def yol_bul(dugum, hedef, yol, sayac):
    """Preorder: köke uğra, sonra sol, sonra sağ alt ağaç.

    Bulunursa True döner ve `yol` kökten hedefe kadar düğümleri içerir.
    Bulunamazsa eklenen düğüm geri çıkarılır (backtracking).
    """
    if dugum is None:
        return False
    sayac.gir()
    yol.append(dugum)
    if len(yol) > sayac.max_yol:
        sayac.max_yol = len(yol)
    if dugum.anahtar == hedef:
        sayac.cik()
        return True
    if yol_bul(dugum.sol, hedef, yol, sayac) or yol_bul(dugum.sag, hedef, yol, sayac):
        sayac.cik()
        return True
    yol.pop()
    sayac.cik()
    return False


def lca_yol(kok, u, v, sayac=None):
    """(LCA anahtarı, hop sayısı, sayaç) döndürür."""
    if sayac is None:
        sayac = Sayac()
    if kok is None:
        raise ValueError("Ağaç boş")
    yol_u, yol_v = [], []
    if not yol_bul(kok, u, yol_u, sayac):
        raise KeyError(f"Sunucu/switch bulunamadı: {u}")
    if not yol_bul(kok, v, yol_v, sayac):
        raise KeyError(f"Sunucu/switch bulunamadı: {v}")
    sayac.max_yol = max(sayac.max_yol, len(yol_u) + len(yol_v))

    ortak = 0
    while (ortak < len(yol_u) and ortak < len(yol_v)
           and yol_u[ortak] is yol_v[ortak]):
        ortak += 1
    lca = yol_u[ortak - 1]
    # yol uzunluğu düğüm sayısıdır; derinlik = uzunluk - 1 (kenar sayısı)
    hop = (len(yol_u) - 1) + (len(yol_v) - 1) - 2 * (ortak - 1)
    return lca.anahtar, hop, sayac


def kokten_yol(kok, hedef):
    """README/CLI için: kökten hedefe yolu anahtar listesi olarak verir."""
    yol = []
    if not yol_bul(kok, hedef, yol, Sayac()):
        raise KeyError(f"Bulunamadı: {hedef}")
    return [d.anahtar for d in yol]
