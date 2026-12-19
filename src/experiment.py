"""Deney: iki yöntemin farklı topoloji, boyut ve sorgu örüntülerinde maliyeti.

Çalıştırma:  python src/experiment.py            (tam deney)
             python src/experiment.py --hizli    (küçük, hızlı deneme)

Çıktılar: results/sonuclar.csv, results/ozet.md
Grafikler için ardından:  python src/plots.py
"""

import argparse
import csv
import gc
import os
import platform
import random
import statistics
import sys
import time
import tracemalloc
from collections import deque

from lca_path import lca_yol
from lca_single import lca_tek_gecis
from topology import agac_uret

sys.setrecursionlimit(100_000)

KOK_DIZIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SONUC_DIZIN = os.path.join(KOK_DIZIN, "results")

YONTEMLER = {"A-yol-cikarma": lca_yol, "B-tek-gecis": lca_tek_gecis}


def sorgu_uret(agac, oruntu, adet, tohum, raf_boyu=8):
    """rastgele : tüm sunuculardan rastgele iki farklı sunucu
    ayni_raf  : rastgele bir raf (ardışık 8 sunucu) seçilir, içinden iki sunucu
    """
    rnd = random.Random(tohum)
    if oruntu == "rastgele":
        return [tuple(rnd.sample(agac.sunucular, 2)) for _ in range(adet)]
    if oruntu == "ayni_raf":
        raflar = agac.raflar(raf_boyu)
        return [tuple(rnd.sample(rnd.choice(raflar), 2)) for _ in range(adet)]
    raise ValueError(oruntu)


def bfs_mesafe(kok, u, v):
    """Bağımsız doğruluk kontrolü: yönsüz grafta BFS ile kenar mesafesi."""
    komsu, yigin = {}, [kok]
    while yigin:
        d = yigin.pop()
        komsu.setdefault(d.anahtar, [])
        for c in (d.sol, d.sag):
            if c is not None:
                komsu[d.anahtar].append(c.anahtar)
                komsu.setdefault(c.anahtar, []).append(d.anahtar)
                yigin.append(c)
    uz, kuyruk = {u: 0}, deque([u])
    while kuyruk:
        x = kuyruk.popleft()
        for y in komsu[x]:
            if y not in uz:
                uz[y] = uz[x] + 1
                kuyruk.append(y)
    return uz[v]


def olc(agac, sorgular, tekrar):
    """Her yöntem için ziyaret, yığın derinliği, bellek ve süre ölçer."""
    sonuc = {}
    cevaplar = {}

    # 1) Sayaçlar ve cevaplar (deterministik, bir kez yeterli)
    for ad, f in YONTEMLER.items():
        ziy, yigin, yol, cev = [], 0, 0, []
        for u, v in sorgular:
            lca, hop, s = f(agac.kok, u, v)
            ziy.append(s.ziyaret)
            yigin = max(yigin, s.max_derinlik)
            yol = max(yol, s.max_yol)
            cev.append((lca, hop))
        cevaplar[ad] = cev
        sonuc[ad] = {"ziyaret_ort": statistics.mean(ziy),
                     "ziyaret_max": max(ziy),
                     "max_yigin": yigin,
                     "max_yol": yol,
                     "hop_ort": statistics.mean(h for _, h in cev)}

    # 2) Bellek: tracemalloc ile sorgu başına tepe ek bellek (en büyüğü)
    for ad, f in YONTEMLER.items():
        tepe = 0
        tracemalloc.start()
        for u, v in sorgular[:50]:
            tracemalloc.reset_peak()
            once = tracemalloc.get_traced_memory()[0]
            f(agac.kok, u, v)
            tepe = max(tepe, tracemalloc.get_traced_memory()[1] - once)
        tracemalloc.stop()
        sonuc[ad]["bellek_kb"] = tepe / 1024

    # 3) Süre: her tekrarda iki yöntem sırayla, toplam süre / sorgu sayısı
    sureler = {ad: [] for ad in YONTEMLER}
    for r in range(tekrar):
        sira = list(YONTEMLER.items())
        if r % 2:
            sira.reverse()       # sıralama etkisini azaltmak için
        for ad, f in sira:
            gc.collect()
            t0 = time.perf_counter()
            for u, v in sorgular:
                f(agac.kok, u, v)
            sureler[ad].append((time.perf_counter() - t0) / len(sorgular) * 1e6)
    for ad in YONTEMLER:
        s = sureler[ad]
        sonuc[ad].update({"sure_us_medyan": statistics.median(s),
                          "sure_us_min": min(s), "sure_us_max": max(s)})

    # 4) Doğruluk: iki yöntem aynı mı + örnek sorgularda BFS ile bağımsız kontrol
    ayni = sum(a == b for a, b in zip(cevaplar["A-yol-cikarma"],
                                       cevaplar["B-tek-gecis"]))
    bfs_ok = sum(bfs_mesafe(agac.kok, u, v) == cevaplar["B-tek-gecis"][i][1]
                 for i, (u, v) in enumerate(sorgular[:20]))
    for ad in YONTEMLER:
        sonuc[ad]["dogru_orani"] = ayni / len(sorgular)
        sonuc[ad]["bfs_kontrol"] = f"{bfs_ok}/{min(20, len(sorgular))}"
    return sonuc


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--hizli", action="store_true")
    p.add_argument("--sorgu", type=int, default=200)
    p.add_argument("--tekrar", type=int, default=5)
    a = p.parse_args()

    boyutlar = [64, 256] if a.hizli else [256, 1024, 4096]
    topolojiler = ["dengeli", "dengesiz", "rastgele"]
    oruntuler = ["rastgele", "ayni_raf"]
    sorgu_sayisi = 50 if a.hizli else a.sorgu
    tekrar = 2 if a.hizli else a.tekrar

    os.makedirs(SONUC_DIZIN, exist_ok=True)
    satirlar = []
    baslangic = time.time()
    for n in boyutlar:
        for topo in topolojiler:
            agac = agac_uret(topo, n, tohum=2026)
            h, dengeli = agac.yukseklik_ve_denge()
            for oruntu in oruntuler:
                sorgular = sorgu_uret(agac, oruntu, sorgu_sayisi, tohum=n)
                sonuc = olc(agac, sorgular, tekrar)
                for ad, r in sonuc.items():
                    satir = {"sunucu": n, "dugum": agac.dugum_sayisi,
                             "topoloji": topo, "yukseklik": h,
                             "oruntu": oruntu, "yontem": ad, **r}
                    satirlar.append(satir)
                    print(f"n={n:5} {topo:9} h={h:5} {oruntu:9} {ad:14} "
                          f"ziyaret={r['ziyaret_ort']:8.1f} "
                          f"süre={r['sure_us_medyan']:9.1f}µs "
                          f"bellek={r['bellek_kb']:7.1f}KB "
                          f"yığın={r['max_yigin']:5} doğru={r['dogru_orani']:.0%}",
                          flush=True)

    csv_yolu = os.path.join(SONUC_DIZIN, "sonuclar.csv")
    with open(csv_yolu, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(satirlar[0].keys()))
        w.writeheader()
        for s in satirlar:
            w.writerow({k: (round(v, 3) if isinstance(v, float) else v)
                        for k, v in s.items()})

    ozet_yaz(satirlar, sorgu_sayisi, tekrar, time.time() - baslangic)
    print(f"\nYazıldı: {csv_yolu}")


def ozet_yaz(satirlar, sorgu_sayisi, tekrar, sure):
    y = []
    y.append("# Deney Sonuçları\n")
    y.append(f"- Ortam: Python {platform.python_version()}, "
             f"{platform.system()} {platform.machine()}")
    y.append(f"- Her koşulda {sorgu_sayisi} sorgu, süre ölçümü {tekrar} tekrar "
             "(medyan; parantezde min–max). Süre = sorgu başına mikro saniye.")
    y.append("- Bellek: tracemalloc ile sorgu başına tepe ek bellek (ilk 50 sorgunun "
             "en büyüğü). Yığın: en büyük özyineleme derinliği (düğüm).")
    y.append(f"- Toplam deney süresi: {sure:.0f} s\n")
    y.append("| Sunucu | Topoloji | h | Örüntü | Yöntem | Ort. ziyaret | "
             "Süre µs medyan (min–max) | Bellek KB | Max yığın | Ort. hop | Doğruluk |")
    y.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for s in satirlar:
        y.append(f"| {s['sunucu']} | {s['topoloji']} | {s['yukseklik']} | "
                 f"{s['oruntu']} | {s['yontem']} | {s['ziyaret_ort']:.1f} | "
                 f"{s['sure_us_medyan']:.1f} ({s['sure_us_min']:.1f}–"
                 f"{s['sure_us_max']:.1f}) | {s['bellek_kb']:.1f} | "
                 f"{s['max_yigin']} | {s['hop_ort']:.1f} | "
                 f"{s['dogru_orani']:.0%} (BFS {s['bfs_kontrol']}) |")
    with open(os.path.join(SONUC_DIZIN, "ozet.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(y) + "\n")


if __name__ == "__main__":
    main()
