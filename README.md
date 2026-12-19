# Ağaçta En Düşük Ortak Ata (LCA) ve Düğüm Mesafesi

**BLM203 – Veri Yapıları ve Algoritma Analizi, Bireysel Ödev**
Gerçek hayat problemi: *Veri merkezi ağacında ortak anahtar (switch) ve hop sayısı*

## Problem

Bir veri merkezinde switch'ler ağaç biçiminde dizilmiştir. Her switch'in iki alt
bağlantısı vardır, sunucular ise yapraklardadır. İki sunucu arasında giden bir paket
önce yukarı çıkar, **en alttaki ortak switch'te** (LCA, en düşük ortak ata) döner,
sonra aşağı iner. Ağ yöneticisi iki şeyi bilmek ister:

- paketin hangi switch'ten döndüğünü,
- paketin kaç **hop** (kenar) yol aldığını.

Bu araç bu iki değeri hesaplar. İki farklı algoritmanın maliyeti de, rastgele ve
aynı rafa yoğunlaşan sorgu örüntülerinde, dengeli ve dengesiz topolojilerde ölçülür.

| Gerçek hayattaki karşılığı | Ders kavramı |
|---|---|
| Switch | İç düğüm. Her birinin tam 2 çocuğu var (proper binary tree) |
| Sunucu | Yaprak |
| Paketin döndüğü switch | En düşük ortak ata (LCA) |
| Hop sayısı | İki düğüm arasındaki kenar sayısı |
| Aynı raf | Soldan sağa ardışık 8 sunucu |

> Ağaç bir **ikili arama ağacı (BST) değildir**. Anahtarlar yalnızca benzersizdir.
> Bu yüzden BST'deki "küçükse sola git" kuralı kullanılamaz ve ağacın dolaşılması gerekir.

Mesafe formülü (derinlik = kökten geçilen kenar sayısı):

```
hop(u, v) = derinlik(u) + derinlik(v) − 2 · derinlik(LCA)
```

## Algoritmalar

### Yöntem A: Kökten yol çıkarma (`src/lca_path.py`)
1. Kökten `u`'ya giden yol **preorder** dolaşma ile bulunur: düğüm yola eklenir,
   hedef bulunamazsa geri dönülürken yoldan çıkarılır (geri izleme / backtracking).
2. Aynı işlem `v` için yapılır.
3. İki yol baştan karşılaştırılır. Son ortak düğüm LCA'dır.
4. `hop = (|yol_u| − 1) + (|yol_v| − 1) − 2·(ortak − 1)`

### Yöntem B: Tek geçiş (`src/lca_single.py`)
Ağaç **postorder** mantığıyla bir kez dolaşılır. Her düğüm, alt ağacında `u` ve
`v`'den kaçının bulunduğunu (0/1/2) döndürür. Sayının ilk kez 2 olduğu düğüm
LCA'dır. Derinlikler aynı geçişte taşınır. İki düğüm de bulunduktan sonra yeni
düğümlere inilmez (erken bitiş).

### Karmaşıklık (n = düğüm sayısı, h = yükseklik)

| | Zaman (en kötü) | Ek bellek |
|---|---|---|
| A: Yol çıkarma | O(n), ağaç en fazla 2 kez dolaşılır | O(h): iki yol listesi + özyineleme yığını |
| B: Tek geçiş | O(n), ağaç en fazla 1 kez dolaşılır | O(h): özyineleme yığını |

- Dengeli ağaçta h = log₂(sunucu) olur.
- Tarak biçimli dengesiz ağaçta h = sunucu − 1 olur.

## Topolojiler (`src/topology.py`)

- **dengeli**: full binary tree. Düğümler **kuyruk** ile level order sırasında
  bağlanır. Sunucu sayısı 2'nin kuvveti olmalıdır.
- **dengesiz**: tarak/zincir biçimi. Her switch'in solunda bir sunucu, sağında bir
  sonraki switch vardır.
- **rastgele**: her switch'te sunucu kümesi rastgele iki parçaya bölünür
  (tohum sabittir, sonuç tekrarlanabilir).

Kurulum sırasında anahtarların benzersizliği kontrol edilir. Ders notundaki
dengeli ağaç tanımı (`|h_sol − h_sağ| ≤ 1`) her ağaç için doğrulanır.

## Kurulum

Gereksinim: Python 3.10+. Algoritmalar ve testler yalnızca standart kütüphaneyi
kullanır. Grafikler için `matplotlib` gerekir.

```bash
git clone <depo-url>
cd lca-veri-merkezi
pip install -r requirements.txt      # sadece grafikler için
```

## Kullanım

```bash
# Tek sorgu
python src/main.py --topoloji dengeli --sunucu 8 --u S3 --v S4

# Ağacı çizdir
python src/main.py --topoloji dengesiz --sunucu 8 --ciz

# Etkileşimli mod (sorguları tek tek yaz, çıkmak için q)
python src/main.py --topoloji rastgele --sunucu 32

# Testler
python -m unittest discover -s tests -v

# Deney (~1.5 dk) ve grafikler
python src/experiment.py
python src/plots.py
```

### Örnek girdi ve çıktı

```
$ python src/main.py --topoloji dengeli --sunucu 8 --u S3 --v S4
Topoloji: dengeli | sunucu: 8 | düğüm: 15 | yükseklik: 3 | dengeli mi: evet

Sorgu: S3 <-> S4
  Kökten yol S3: SW1 -> SW2 -> SW5 -> S3
  Kökten yol S4: SW1 -> SW2 -> SW5 -> S4
  Paketin döndüğü switch (LCA): SW5
  Hop sayısı                  : 2
  Yöntem A (yol çıkarma) : ziyaret=    15  max yığın=    4  max yol=8
  Yöntem B (tek geçiş)   : ziyaret=     8  max yığın=    4
  İki yöntem aynı sonucu verdi.
```

Hatalı girdi örneği: `--u S1 --v X9` → `Hata: Sunucu/switch bulunamadı: X9`

## Sistem akışı

```
 Topoloji üret (dengeli / dengesiz / rastgele)
        │   anahtar benzersizliği + yükseklik/denge kontrolü
        ▼
 Sorgu üret (rastgele / aynı raf)  ──►  Yöntem A  ──┐
                                     └►  Yöntem B  ──┤
                                                      ▼
            ziyaret sayısı, yığın derinliği, bellek, süre, doğruluk
                                                      ▼
                       results/sonuclar.csv, ozet.md, sekil*.png
```

## Testler (`tests/test_lca.py`)

13 test bulunur: normal, sınır ve hatalı girdiler.

- **Normal ve sınır durumlar:** kardeş sunucular, kökün iki yanı, ders notundaki
  örnek ağaç (elle hesaplanmış cevaplar), u = v, ata–torun, tek düğümlü ağaç,
  yüksekliği 4095 olan dengesiz ağaç.
- **Hatalı girdiler:** ağaçta olmayan anahtar, boş ağaç, tekrar eden anahtar,
  geçersiz boyut.
- **Bağımsız doğrulama:** 3 topolojide 1000 rastgele sorgu için A ve B'nin
  sonuçları birbiriyle karşılaştırılır. Hop sayısı ayrıca, ağaç yönsüz graf gibi
  ele alınıp **BFS** ile bulunan mesafeyle karşılaştırılır.

## Deney sonuçları

Ortam: Python 3.13, Linux x86_64, 2 çekirdek.

- Boyutlar: 256 / 1024 / 4096 sunucu.
- Her koşulda 200 sorgu kullanıldı.
- Süre 5 tekrarla ölçüldü (medyan, min–max).
- Tablonun tamamı: [`results/ozet.md`](results/ozet.md). Ham veri: [`results/sonuclar.csv`](results/sonuclar.csv).

Sorgu başına ortalama ziyaret edilen düğüm sayısı (4096 sunucu, 8191 düğüm):

| Topoloji (h) | Örüntü | A: yol çıkarma | B: tek geçiş |
|---|---|---|---|
| dengeli (12) | rastgele | 8195 | 5451 |
| dengeli (12) | aynı raf | 8494 | 4249 |
| dengesiz (4095) | rastgele | 8185 | 5447 |
| dengesiz (4095) | aynı raf | 8484 | 4245 |

![Ziyaret](results/sekil1_ziyaret.png)
![Yığın derinliği](results/sekil2_yigin.png)
![Süre](results/sekil3_sure.png)
![Bellek](results/sekil4_bellek.png)

### Yorum

- **Doğruluk:** 18 koşulun hepsinde (3 boyut × 3 topoloji × 2 örüntü) iki yöntem %100 aynı sonucu verdi. BFS ile
  yapılan bağımsız kontroller de tuttu.
- **Ziyaret sayısı:**
  - Bir düğümü bulmanın maliyeti, onun preorder sırasındaki konumudur.
  - **A**, `u` ve `v` için iki ayrı arama yapar. Bu yüzden ortalama ≈ 2n ziyaret eder
    (n = sunucu sayısı; ağaçta 2n − 1 düğüm var).
  - **B** yalnızca daha geç bulunan düğüme kadar gider. Rastgele sorgularda bu
    ≈ 1.33n eder (iki rastgele konumun büyüğünün beklenen değeri ≈ ⅔ · 2n).
  - Aynı raf sorgularında iki sunucu yan yanadır. B ≈ n ziyarete iner, yani A'nın
    yarısı kadar. A bu durumdan kazanç sağlamaz, çünkü iki araması da baştan başlar.
- **Ağaç dengesi:**
  - Ziyaret sayısını değiştirmez (iki yöntem de O(n)).
  - Değiştirdiği şey **çağrı yığını derinliği ve bellektir**.
  - Dengeli ağaçta yığın derinliği 13'tür. Dengesiz ağaçta 4096'ya çıkar (Şekil 2).
    Bu, teorideki O(h) ek bellekle uyumludur.
- **Bellek:**
  - Dengeli ağaçta iki yöntem de 1 KB'ın altında kalır.
  - Dengesiz ağaçta ikisi de h ile doğrusal büyür.
  - B'nin Python'da daha fazla bellek göstermesi dile özgü bir etkidir: her
    özyineleme çağrısı bir `derinlik` tamsayısı taşır ve Python 256'dan büyük
    tamsayıları ayrı nesne olarak tutar.
  - A ise yol listelerini (≈ 2h referans) saklar.
  - Asimptotik olarak ikisi de O(h)'dir.
- **Süre:** Ziyaret sayısını izler. B her koşulda daha hızlıdır. Aynı raf
  sorgularında fark en büyüktür. Ölçümlerde ortam kaynaklı bir değişkenlik vardır;
  grafiklerde min–max aralığı olarak gösterilmiştir.

### Karşılaşılan zorluklar

1. **Özyineleme limiti:** Dengesiz ağaçta yükseklik 4095'tir. Python'un varsayılan
   özyineleme limiti 1000 olduğu için `sys.setrecursionlimit` ile artırıldı.
   Ağaç kurma ve doğrulama işlemleri ise **açık yığın** ile iteratif yazıldı.
2. **Erken bitiş hatası:** B'nin ilk sürümü yalnızca bir düğümün *kendi* alt
   ağacında iki hedefin de bulunup bulunmadığına bakıyordu. Bu yüzden bazı
   sorgularda A'dan bile fazla düğüm ziyaret ediyordu. Test T-13 bunu yakaladı.
   Çözüm: "iki hedef de bulundu mu?" bilgisi global tutuldu.

## Depo yapısı

```
src/node.py          Dugum sınıfı ve maliyet sayacı
src/topology.py      dengeli / dengesiz / rastgele ağaç üretimi, denge kontrolü
src/lca_path.py      Yöntem A: kökten yol çıkarma
src/lca_single.py    Yöntem B: tek geçiş
src/main.py          komut satırı aracı
src/experiment.py    deneyler → results/sonuclar.csv, results/ozet.md
src/plots.py         grafikler → results/sekil*.png
tests/test_lca.py    birim testleri
```

## Kaynaklar

- BLM203 ders notları: Ağaçlar (ikili ağaç, dolaşma algoritmaları, dengeli ağaç),
  Ağaç Veri Yapısı Alıştırmaları (ata, derinlik, yükseklik), Ağaç Dolaşma
  Alıştırmaları, Arama Ağaçları, Graph (DFS, BFS), Arama ve Sıralama
  Algoritmaları (Big-O).
- Python standart kütüphanesi belgeleri (`tracemalloc`, `time.perf_counter`, `unittest`).
- Veriler sentetiktir; kişisel veri kullanılmamıştır.
