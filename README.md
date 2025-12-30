# Collatz Tabanlı Sözde Rastgele Sayı Üreteci

`main.py`, Collatz (3x + 1) dönüşümünü kullanarak sözde rastgele sayılar üretir. Başlangıç değeri (seed) verilmezse nanosecond seviyesinde sistem zamanı kullanılır.

## Gereksinim
- Python 3.10+ (ek bağımlılık yok)

## Kullanım
- Varsayılan akış: `python main.py`
  - Başlangıç seed değeri ekrana yazılır.
  - 0-100 arası 200 sayı üretilir; ilk 10 tanesi gösterilir.
- Farklı aralık veya adet için `SimpleCollatzPRNG.generate(low, high)` çağrısını ve döngü sayısını kod içinde güncelleyin.

Örnek çıktı:
```
Başlangıç Seed Değeri: 1716998470192828600
Collatz tabanlı 200 adet sözde rastgele sayı (0-100 arası):
İlk 10 sayı:
[57, 86, 22, 40, 54, 82, 93, 15, 91, 61]
...
```

## Algoritma Özeti
- Collatz adımı: değer çiftse 2'ye bölünür, tekse 3x+1 uygulanır.
- Değer 1'e düşerse 4-2-1 döngüsünde takılmamak için sistem zamanından yeni bir karıştırma yapılır.
- Üretilen ham değer, `generate(low, high)` ile hedef aralığa mod alınarak indirgenir.

> Kriptografik amaçlarla uygun değildir; deterministik bir PRNG'dir.
