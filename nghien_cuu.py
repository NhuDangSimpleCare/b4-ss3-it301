"""Nghiên cứu mở rộng: đo tốc độ Timsort (hàm sorted) trên các dạng dữ liệu
và minh họa tính ổn định (stability) với ví dụ bằng điểm.
Chạy: python nghien_cuu.py
"""
import random
import timeit


def measure_ms(data, repeat=5):
    """Đo thời gian nhỏ nhất (ms) của sorted(data) qua repeat lần."""
    times = timeit.repeat(lambda: sorted(data), repeat=repeat, number=1)
    return min(times) * 1000


def main():
    n = 200000
    rng = random.Random(42)

    data_random = [rng.randint(0, n) for _ in range(n)]
    data_sorted = list(range(n))
    data_reversed = list(range(n, 0, -1))

    # Đã xếp nhưng đảo ngẫu nhiên 1% vị trí (0.5% số cặp hoán đổi)
    data_nearly = list(range(n))
    swaps = n // 200  # 1000 cặp = 2000 phần tử = 1% của 200.000
    for _ in range(swaps):
        i = rng.randrange(n)
        j = rng.randrange(n)
        data_nearly[i], data_nearly[j] = data_nearly[j], data_nearly[i]

    print(f"Đo sorted() trên {n:,} số nguyên (ms, lấy min trong 5 lần):")
    print(f"Ngẫu nhiên     : {measure_ms(data_random):.2f} ms")
    print(f"Đã xếp         : {measure_ms(data_sorted):.2f} ms")
    print(f"Xếp ngược      : {measure_ms(data_reversed):.2f} ms")
    print(f"Đã xếp, đảo 1% : {measure_ms(data_nearly):.2f} ms")

    # Minh họa tính ổn định (stability) trên dữ liệu bằng điểm
    sample = [
        ["An", 2000],
        ["Bình", 2500],
        ["Chi", 2000],
        ["Dũng", 2500],
        ["Em", 2000],
    ]
    ranked = sorted(sample, key=lambda p: p[1], reverse=True)
    print("\nMinh họa tính ổn định (bằng điểm giữ nguyên thứ tự đăng ký):")
    print("Trước khi xếp:", sample)
    print("Sau khi xếp  :", ranked)


if __name__ == "__main__":
    main()
