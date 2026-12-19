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
    if _ikisi_bulundu(durum):    
        return 0                   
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
    if bulunan == 2 and durum.lca is None:
        durum.lca = dugum
        durum.derinlik_lca = derinlik
    sayac.cik()
    return bulunan


def lca_tek_gecis(kok, u, v, sayac=None):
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
