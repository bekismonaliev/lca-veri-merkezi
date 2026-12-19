# Deney Sonuçları

- Ortam: Python 3.13.18, Linux x86_64
- Her koşulda 200 sorgu, süre ölçümü 5 tekrar (medyan; parantezde min–max). Süre = sorgu başına mikro saniye.
- Bellek: tracemalloc ile sorgu başına tepe ek bellek (ilk 50 sorgunun en büyüğü). Yığın: en büyük özyineleme derinliği (düğüm).
- Toplam deney süresi: 90 s

| Sunucu | Topoloji | h | Örüntü | Yöntem | Ort. ziyaret | Süre µs medyan (min–max) | Bellek KB | Max yığın | Ort. hop | Doğruluk |
|---|---|---|---|---|---|---|---|---|---|---|
| 256 | dengeli | 8 | rastgele | A-yol-cikarma | 518.3 | 104.2 (98.1–152.0) | 0.4 | 9 | 13.9 | 100% (BFS 20/20) |
| 256 | dengeli | 8 | rastgele | B-tek-gecis | 343.2 | 97.8 (97.4–121.1) | 0.3 | 9 | 13.9 | 100% (BFS 20/20) |
| 256 | dengeli | 8 | ayni_raf | A-yol-cikarma | 488.7 | 100.4 (96.9–130.8) | 0.4 | 9 | 5.0 | 100% (BFS 20/20) |
| 256 | dengeli | 8 | ayni_raf | B-tek-gecis | 246.9 | 65.5 (56.4–66.1) | 0.3 | 9 | 5.0 | 100% (BFS 20/20) |
| 256 | dengesiz | 255 | rastgele | A-yol-cikarma | 512.4 | 104.8 (99.4–116.4) | 4.1 | 256 | 86.5 | 100% (BFS 20/20) |
| 256 | dengesiz | 255 | rastgele | B-tek-gecis | 340.7 | 85.0 (80.1–98.2) | 0.3 | 256 | 86.5 | 100% (BFS 20/20) |
| 256 | dengesiz | 255 | ayni_raf | A-yol-cikarma | 482.6 | 93.6 (93.4–96.7) | 4.4 | 256 | 5.0 | 100% (BFS 20/20) |
| 256 | dengesiz | 255 | ayni_raf | B-tek-gecis | 244.3 | 57.3 (57.0–61.1) | 0.3 | 256 | 5.0 | 100% (BFS 20/20) |
| 256 | rastgele | 15 | rastgele | A-yol-cikarma | 521.7 | 98.9 (97.9–101.1) | 0.5 | 16 | 16.6 | 100% (BFS 20/20) |
| 256 | rastgele | 15 | rastgele | B-tek-gecis | 345.2 | 85.7 (85.0–87.7) | 0.3 | 16 | 16.6 | 100% (BFS 20/20) |
| 256 | rastgele | 15 | ayni_raf | A-yol-cikarma | 492.0 | 90.4 (89.7–92.9) | 0.5 | 16 | 7.1 | 100% (BFS 20/20) |
| 256 | rastgele | 15 | ayni_raf | B-tek-gecis | 249.1 | 56.6 (56.3–58.4) | 0.3 | 16 | 7.1 | 100% (BFS 20/20) |
| 1024 | dengeli | 10 | rastgele | A-yol-cikarma | 2166.7 | 462.5 (439.7–510.1) | 0.4 | 11 | 18.0 | 100% (BFS 20/20) |
| 1024 | dengeli | 10 | rastgele | B-tek-gecis | 1417.9 | 365.1 (343.1–404.5) | 0.3 | 11 | 18.0 | 100% (BFS 20/20) |
| 1024 | dengeli | 10 | ayni_raf | A-yol-cikarma | 2216.1 | 414.1 (411.7–465.6) | 0.4 | 11 | 4.7 | 100% (BFS 20/20) |
| 1024 | dengeli | 10 | ayni_raf | B-tek-gecis | 1110.3 | 256.7 (254.7–289.8) | 0.3 | 11 | 4.7 | 100% (BFS 20/20) |
| 1024 | dengesiz | 1023 | rastgele | A-yol-cikarma | 2158.7 | 504.6 (486.6–672.5) | 16.5 | 1023 | 337.0 | 100% (BFS 20/20) |
| 1024 | dengesiz | 1023 | rastgele | B-tek-gecis | 1414.4 | 376.5 (373.1–534.8) | 23.9 | 1023 | 337.0 | 100% (BFS 20/20) |
| 1024 | dengesiz | 1023 | ayni_raf | A-yol-cikarma | 2208.4 | 620.1 (509.3–686.4) | 17.5 | 1020 | 4.7 | 100% (BFS 20/20) |
| 1024 | dengesiz | 1023 | ayni_raf | B-tek-gecis | 1107.0 | 332.8 (293.7–362.0) | 24.1 | 1020 | 4.7 | 100% (BFS 20/20) |
| 1024 | rastgele | 22 | rastgele | A-yol-cikarma | 2167.8 | 412.2 (404.0–437.0) | 0.5 | 23 | 21.5 | 100% (BFS 20/20) |
| 1024 | rastgele | 22 | rastgele | B-tek-gecis | 1418.7 | 348.8 (347.1–428.5) | 0.3 | 23 | 21.5 | 100% (BFS 20/20) |
| 1024 | rastgele | 22 | ayni_raf | A-yol-cikarma | 2217.4 | 422.9 (402.3–438.1) | 0.5 | 23 | 6.2 | 100% (BFS 20/20) |
| 1024 | rastgele | 22 | ayni_raf | B-tek-gecis | 1111.4 | 256.3 (253.0–282.5) | 0.3 | 23 | 6.2 | 100% (BFS 20/20) |
| 4096 | dengeli | 12 | rastgele | A-yol-cikarma | 8194.7 | 1671.4 (1619.3–1713.5) | 0.5 | 13 | 21.9 | 100% (BFS 20/20) |
| 4096 | dengeli | 12 | rastgele | B-tek-gecis | 5451.2 | 1445.5 (1315.1–1552.7) | 0.3 | 13 | 21.9 | 100% (BFS 20/20) |
| 4096 | dengeli | 12 | ayni_raf | A-yol-cikarma | 8493.7 | 2613.9 (2552.3–2637.2) | 0.5 | 13 | 4.8 | 100% (BFS 20/20) |
| 4096 | dengeli | 12 | ayni_raf | B-tek-gecis | 4249.4 | 1630.9 (1569.8–1635.2) | 0.3 | 13 | 4.8 | 100% (BFS 20/20) |
| 4096 | dengesiz | 4095 | rastgele | A-yol-cikarma | 8184.5 | 2488.0 (2192.0–3193.8) | 61.1 | 4043 | 1356.4 | 100% (BFS 20/20) |
| 4096 | dengesiz | 4095 | rastgele | B-tek-gecis | 5446.7 | 1887.1 (1615.5–2519.9) | 116.9 | 4043 | 1356.4 | 100% (BFS 20/20) |
| 4096 | dengesiz | 4095 | ayni_raf | A-yol-cikarma | 8483.6 | 2487.7 (2188.9–2553.2) | 64.8 | 4044 | 5.2 | 100% (BFS 20/20) |
| 4096 | dengesiz | 4095 | ayni_raf | B-tek-gecis | 4245.0 | 1341.6 (1274.8–1426.6) | 114.6 | 4044 | 5.2 | 100% (BFS 20/20) |
| 4096 | rastgele | 29 | rastgele | A-yol-cikarma | 8198.4 | 2234.4 (1514.5–2258.7) | 0.7 | 30 | 28.3 | 100% (BFS 20/20) |
| 4096 | rastgele | 29 | rastgele | B-tek-gecis | 5453.5 | 1548.4 (1432.6–1889.4) | 0.3 | 30 | 28.3 | 100% (BFS 20/20) |
| 4096 | rastgele | 29 | ayni_raf | A-yol-cikarma | 8497.4 | 1647.1 (1555.2–1683.6) | 0.7 | 30 | 7.2 | 100% (BFS 20/20) |
| 4096 | rastgele | 29 | ayni_raf | B-tek-gecis | 4251.9 | 992.3 (973.7–1383.0) | 0.3 | 30 | 7.2 | 100% (BFS 20/20) |
