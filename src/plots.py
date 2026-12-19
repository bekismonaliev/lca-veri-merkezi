"""results/sonuclar.csv dosyasından rapor grafiklerini üretir (results/*.png)."""

import csv
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SONUC = os.path.join(KOK, "results")

RENK = {"A-yol-cikarma": "#257de0", "B-tek-gecis": "#f47230"}
ETIKET = {"A-yol-cikarma": "A: kökten yol çıkarma", "B-tek-gecis": "B: tek geçiş"}
TOPO_RENK = {"dengeli": "#257de0", "dengesiz": "#f47230", "rastgele": "#00b894"}
METIN, IKINCIL = "#191919", "#666666"

plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": "#cccccc", "axes.labelcolor": METIN,
    "xtick.color": IKINCIL, "ytick.color": IKINCIL, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#eeeeee",
    "grid.linewidth": 0.8, "legend.frameon": False, "savefig.dpi": 160,
})


def oku():
    with open(os.path.join(SONUC, "sonuclar.csv"), encoding="utf-8") as fh:
        satirlar = list(csv.DictReader(fh))
    for s in satirlar:
        for k in ("sunucu", "yukseklik", "max_yigin"):
            s[k] = int(s[k])
        for k in ("ziyaret_ort", "sure_us_medyan", "sure_us_min",
                  "sure_us_max", "bellek_kb"):
            s[k] = float(s[k])
    return satirlar


def sec(veri, **kosul):
    r = [s for s in veri if all(s[k] == v for k, v in kosul.items())]
    return sorted(r, key=lambda s: s["sunucu"])


def eksen_n(ax, nler):
    ax.set_xscale("log", base=2)
    ax.set_xticks(nler)
    ax.set_xticklabels([str(n) for n in nler])
    ax.set_xlabel("Sunucu sayısı (n)")


def ciz_yontem(ax, veri, deger, fmt="{:.0f}", **kosul):
    for y in RENK:
        r = sec(veri, yontem=y, **kosul)
        x = [s["sunucu"] for s in r]
        ax.plot(x, [s[deger] for s in r], color=RENK[y], lw=2, marker="o",
                ms=7, mec="white", mew=2, label=ETIKET[y])
        ax.annotate(fmt.format(r[-1][deger]), (x[-1], r[-1][deger]),
                    textcoords="offset points", xytext=(8, -3), color=METIN,
                    fontsize=9)
    return [s["sunucu"] for s in r]


def sekil_ziyaret(veri):
    fig, eks = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    for ax, (oruntu, baslik) in zip(eks, [("rastgele", "Rastgele sorgular"),
                                          ("ayni_raf", "Aynı raf sorguları")]):
        nler = ciz_yontem(ax, veri, "ziyaret_ort", topoloji="dengeli", oruntu=oruntu)
        ax.plot(nler, [2 * n for n in nler], color=IKINCIL, lw=1, ls="--",
                label="2n (referans)")
        eksen_n(ax, nler)
        ax.set_title(baslik, color=METIN, loc="left")
    eks[0].set_ylabel("Sorgu başına ortalama ziyaret")
    eks[0].legend(loc="upper left")
    fig.suptitle("Şekil 1. Ziyaret edilen düğüm sayısı (dengeli ağaç)",
                 x=0.01, ha="left", color=METIN)
    fig.tight_layout()
    fig.savefig(os.path.join(SONUC, "sekil1_ziyaret.png"))
    plt.close(fig)


def sekil_yigin(veri):
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for topo, renk in TOPO_RENK.items():
        r = sec(veri, topoloji=topo, oruntu="rastgele", yontem="B-tek-gecis")
        x = [s["sunucu"] for s in r]
        y = [s["yukseklik"] + 1 for s in r]
        ax.plot(x, y, color=renk, lw=2, marker="o", ms=7, mec="white", mew=2,
                label=topo)
        ax.annotate(f"{topo}: h={r[-1]['yukseklik']}", (x[-1], y[-1]),
                    textcoords="offset points", xytext=(-8, 8), ha="right",
                    color=METIN, fontsize=9)
    ax.set_yscale("log", base=2)
    eksen_n(ax, x)
    ax.set_ylabel("En büyük özyineleme derinliği (h + 1)")
    ax.legend(loc="upper left")
    ax.set_title("Şekil 2. Ağaç dengesi ve çağrı yığını derinliği",
                 loc="left", color=METIN)
    fig.tight_layout()
    fig.savefig(os.path.join(SONUC, "sekil2_yigin.png"))
    plt.close(fig)


def sekil_sure(veri):
    fig, eks = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    for ax, topo in zip(eks, ["dengeli", "dengesiz"]):
        for y in RENK:
            r = sec(veri, topoloji=topo, oruntu="rastgele", yontem=y)
            x = [s["sunucu"] for s in r]
            med = [s["sure_us_medyan"] / 1000 for s in r]
            alt = [m - s["sure_us_min"] / 1000 for m, s in zip(med, r)]
            ust = [s["sure_us_max"] / 1000 - m for m, s in zip(med, r)]
            ax.errorbar(x, med, yerr=[alt, ust], color=RENK[y], lw=2, marker="o",
                        ms=7, mec="white", mew=2, capsize=4, label=ETIKET[y])
        eksen_n(ax, x)
        ax.set_title(f"{topo.capitalize()} ağaç, rastgele sorgular",
                     loc="left", color=METIN)
    eks[0].set_ylabel("Sorgu başına süre (ms), medyan ve min–max")
    eks[0].legend(loc="upper left")
    fig.suptitle("Şekil 3. Çalışma süresi (5 tekrar)", x=0.01, ha="left",
                 color=METIN)
    fig.tight_layout()
    fig.savefig(os.path.join(SONUC, "sekil3_sure.png"))
    plt.close(fig)


def sekil_bellek(veri):
    fig, eks = plt.subplots(1, 2, figsize=(10, 4))
    for ax, topo in zip(eks, ["dengeli", "dengesiz"]):
        nler = ciz_yontem(ax, veri, "bellek_kb", fmt="{:.1f}", topoloji=topo,
                          oruntu="rastgele")
        eksen_n(ax, nler)
        ax.set_ylim(bottom=0)
        ax.set_title(f"{topo.capitalize()} ağaç", loc="left", color=METIN)
    eks[0].set_ylabel("Sorgu başına tepe ek bellek (KB)")
    eks[0].legend(loc="lower right")
    fig.suptitle("Şekil 4. Ek bellek (tracemalloc), rastgele sorgular",
                 x=0.01, ha="left", color=METIN)
    fig.tight_layout()
    fig.savefig(os.path.join(SONUC, "sekil4_bellek.png"))
    plt.close(fig)


if __name__ == "__main__":
    v = oku()
    sekil_ziyaret(v)
    sekil_yigin(v)
    sekil_sure(v)
    sekil_bellek(v)
    print("Grafikler results/ klasörüne yazıldı.")
