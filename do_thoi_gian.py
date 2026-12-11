"""Đo thời gian move_all_to_backup bằng timeit với n = 25 000, 50 000, 100 000."""
import timeit

from ai_phong_thi import move_all_to_backup
from phong_thi import ExamRoom


def make_room(n):
    room = ExamRoom(capacity=2, log_size=5)
    for i in range(n):
        room.waiting.append(f"HV{i:06d}")
    return room


def measure_ms(n, repeats=3):
    best_sec = float("inf")
    for _ in range(repeats):
        room = make_room(n)
        elapsed = timeit.timeit(lambda: move_all_to_backup(room), number=1)
        if elapsed < best_sec:
            best_sec = elapsed
    return best_sec * 1000.0


if __name__ == "__main__":
    sizes = [25_000, 50_000, 100_000]
    prev = None
    print(f"{'n':>10} | {'Thời gian (ms)':>15} | {'Tỉ lệ':>8}")
    print("-" * 40)
    for n in sizes:
        ms = measure_ms(n)
        ratio = "-" if prev is None else f"x{ms / prev:.2f}"
        print(f"{n:>10} | {ms:>15.2f} | {ratio:>8}")
        prev = ms
