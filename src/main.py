"""Komut satırı aracı: iki sunucu arasındaki ortak switch (LCA) ve hop sayısı.

Örnekler:
  python src/main.py --topoloji dengeli --sunucu 16 --u S3 --v S12
  python src/main.py --topoloji dengesiz --sunucu 8 --ciz
  python src/main.py --topoloji dengeli --sunucu 8        (etkileşimli mod)
"""

import argparse
import sys

from lca_path import kokten_yol, lca_yol
from lca_single import lca_tek_gecis
from topology import agac_ciz, agac_uret

sys.setrecursionlimit(100_000)


def yol_yazi(yol, en_fazla=12):
    """Uzun yolları kısaltarak yazdırır (dengesiz ağaçta yol binlerce olabilir)."""
    if len(yol) <= en_fazla:
        return " -> ".join(yol)
    return (" -> ".join(yol[:5]) + f" -> ... ({len(yol) - 10} düğüm) ... -> "
            + " -> ".join(yol[-5:]))


def sorgula(agac, u, v):
    lca_a, hop_a, s_a = lca_yol(agac.kok, u, v)
    lca_b, hop_b, s_b = lca_tek_gecis(agac.kok, u, v)
    print(f"\nSorgu: {u} <-> {v}")
    print(f"  Kökten yol {u}: {yol_yazi(kokten_yol(agac.kok, u))}")
    print(f"  Kökten yol {v}: {yol_yazi(kokten_yol(agac.kok, v))}")
    print(f"  Paketin döndüğü switch (LCA): {lca_a}")
    print(f"  Hop sayısı                  : {hop_a}")
    print(f"  Yöntem A (yol çıkarma) : ziyaret={s_a.ziyaret:>6}  "
          f"max yığın={s_a.max_derinlik:>5}  max yol={s_a.max_yol}")
    print(f"  Yöntem B (tek geçiş)   : ziyaret={s_b.ziyaret:>6}  "
          f"max yığın={s_b.max_derinlik:>5}")
    if (lca_a, hop_a) != (lca_b, hop_b):
        print("  UYARI: yöntemler farklı sonuç verdi!")
    else:
        print("  İki yöntem aynı sonucu verdi.")


def main(argv=None):
    p = argparse.ArgumentParser(description="Veri merkezi ağacında LCA ve hop sayısı")
    p.add_argument("--topoloji", choices=["dengeli", "dengesiz", "rastgele"],
                   default="dengeli")
    p.add_argument("--sunucu", type=int, default=8, help="sunucu (yaprak) sayısı")
    p.add_argument("--tohum", type=int, default=0, help="rastgele topoloji tohumu")
    p.add_argument("--u", help="birinci sunucu, ör. S3")
    p.add_argument("--v", help="ikinci sunucu, ör. S6")
    p.add_argument("--ciz", action="store_true", help="ağacı metin olarak çiz")
    a = p.parse_args(argv)

    try:
        agac = agac_uret(a.topoloji, a.sunucu, a.tohum)
    except ValueError as e:
        print(f"Hata: {e}")
        return 1

    h, dengeli = agac.yukseklik_ve_denge()
    print(f"Topoloji: {agac.ad} | sunucu: {len(agac.sunucular)} | "
          f"düğüm: {agac.dugum_sayisi} | yükseklik: {h} | "
          f"dengeli mi: {'evet' if dengeli else 'hayır'}")
    if a.ciz:
        print("\n(ağaç sola yatırılmış çizilir: kök solda, sağ çocuk yukarıda)")
        print(agac_ciz(agac))

    if a.u and a.v:
        try:
            sorgula(agac, a.u, a.v)
        except KeyError as e:
            print(f"Hata: {e.args[0]}")
            return 1
        return 0

    if a.u or a.v:
        print("Hata: --u ve --v birlikte verilmelidir.")
        return 1

    if a.ciz:
        return 0

    print("Etkileşimli mod. İki sunucu adı girin (ör. 'S1 S5'), çıkmak için 'q'.")
    while True:
        try:
            satir = input("> ").strip()
        except EOFError:
            break
        if satir.lower() in ("q", "quit", "çık", "cik"):
            break
        parcalar = satir.split()
        if len(parcalar) != 2:
            print("İki ad girin, ör. S1 S5")
            continue
        try:
            sorgula(agac, parcalar[0], parcalar[1])
        except KeyError as e:
            print(f"Hata: {e.args[0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
