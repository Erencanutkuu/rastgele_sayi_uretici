# XORShift Rastgele Sayı Üreteci

`main.py`, hafif bir 32-bit XORShift RNG ile rastgele tamsayılar üretir. İsteğe bağlı tohum (seed) verilirse tekrarlanabilir, verilmezse sistem zamanı kullanılır.

## Gereksinim
- Python 3.10+ (ek bağımlılık yok)

## Kullanım
- Belirli adet üret: `python main.py -n 10`
- Tohumlu üretim: `python main.py -n 5 -s 12345`

Örnek çıktı:
```
01: 2558090608
02:  855614562
03:  506478306
04:  725437161
05: 2252137481
```

## Algoritma (kısa)
- XORShift32 kullanır: x ^= x << 13; x ^= x >> 17; x ^= x << 5.
- İç durum 0 olursa kilitlenmesin diye 0xA5A5A5A5 ile başlatılır.
- `random()` 0-1 arası kayan nokta verir; komut satırı sadece 32-bit tamsayıyı listeler.
