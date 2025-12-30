import time

class SimpleCollatzPRNG:
    """
    Collatz (3x + 1) kuralını temel alan
    sözde rastgele sayı üreteci (PRNG).

    Amaç:
    - Deterministik bir matematiksel kuraldan
      rastgeleye benzer bir sayı dizisi üretmek
    """

    def __init__(self, seed=None):
        """
        Başlangıç değeri (seed) belirlenir.
        Seed verilmezse zaman bilgisi kullanılır.
        """
        if seed is None:
            self.value = int(time.time_ns())
            if self.value == 0:
                self.value = 98765
        else:
            self.value = seed

    def step(self):
        """
        Collatz dönüşümünün tek adımı uygulanır.
        """
        if self.value % 2 == 0:
            self.value //= 2
        else:
            self.value = self.value * 3 + 1

        # 1 değerine düşüldüğünde dizi 4-2-1 döngüsüne girer.
        # Bu durumu engellemek için yeniden karıştırma yapılır.
        if self.value == 1:
            self.value = int(time.time_ns()) & 0xFFFFFFFF

        return self.value

    def generate(self, low, high):
        """
        Üretilen değeri verilen aralığa indirger.
        """
        raw = self.step()
        return low + (raw % (high - low + 1))


# ------------------ ANA PROGRAM ------------------
if __name__ == "__main__":
    generator = SimpleCollatzPRNG()

    print("Başlangıç Seed Değeri:", generator.value)
    print("Collatz tabanlı 200 adet sözde rastgele sayı (0-100 arası):")

    numbers = []
    for _ in range(200):
        numbers.append(generator.generate(0, 100))

    # İlk 10 sayı gösterilir
    print("İlk 10 sayı:")
    print(numbers[:10])
    print("...")
