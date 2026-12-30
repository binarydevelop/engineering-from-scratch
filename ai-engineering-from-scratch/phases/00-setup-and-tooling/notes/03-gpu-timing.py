import time
import torch

print("GPU available:", torch.backends.mps.is_available())


def time_it(device, size):
    a = torch.rand(size, size, device=device)
    b = torch.rand(size, size, device=device)
    (a @ b).sum().item()  # warm-up run, not timed

    start = time.perf_counter()
    for _ in range(20):
        (a @ b).sum().item()  # .item() waits for the answer
    return (time.perf_counter() - start) / 20 * 1000


for size in [10, 100, 1000, 4000]:
    cpu = time_it("cpu", size)
    gpu = time_it("mps", size)
    print(f"{size:>5} x {size:<5} CPU {cpu:9.3f} ms   GPU {gpu:9.3f} ms")
