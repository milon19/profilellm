"""Chapter 1 exercises. Write your own code; replace each `raise NotImplementedError`.

Check with:  uv run pytest chapters/ch01_tensors
Stuck? In Claude Code type:  /hint ch01 <exercise number>
"""
import torch


def ex1_last_column() -> torch.Tensor:
    """Make a tensor of the numbers 1 to 20, reshape it to 4 rows x 5 columns,
    and return the last column."""
    raise NotImplementedError


def ex2_broadcast_shape() -> tuple[int, ...]:
    """WITHOUT running code first: return the shape you predict for
        torch.zeros(32, 1, 64) + torch.zeros(8, 1)
    as a tuple, e.g. (1, 2, 3). Then run it to check yourself."""
    raise NotImplementedError


def ex3_batched_matmul_shape() -> tuple[int, ...]:
    """x has shape (8, 10, 64), W has shape (64, 16).
    Return the shape of x @ W as a tuple. Write WHY it works in notes.md."""
    raise NotImplementedError


def ex4_row_normalize(t: torch.Tensor) -> torch.Tensor:
    """Divide each row of a 2D tensor by its row sum, so every row sums to 1.
    Use keepdim."""
    raise NotImplementedError


def ex5_softmax(x: torch.Tensor) -> torch.Tensor:
    """Softmax along the LAST dimension, written yourself:
        exp(x - max) / sum(exp(x - max))
    Do not call torch.softmax or F.softmax. Also answer in notes.md:
    why subtract the max?"""
    raise NotImplementedError


def ex6_time_matmul(n: int = 2000) -> dict[str, float]:
    """Energy warm-up. Time an (n x n) @ (n x n) matrix multiply and return seconds:
        {"cpu_fp32": ..., "gpu_fp32": ..., "gpu_fp16": ...}
    Use journey.get_device() for the GPU and journey.device.sync(device) before
    stopping the clock (time.perf_counter). Do one warm-up multiply before timing.
    If no GPU is available, leave out the gpu keys."""
    raise NotImplementedError


if __name__ == "__main__":
    # Quick manual run: uv run python chapters/ch01_tensors/exercises.py
    for name, fn in [("ex1", ex1_last_column), ("ex2", ex2_broadcast_shape),
                     ("ex3", ex3_batched_matmul_shape)]:
        try:
            print(name, fn())
        except NotImplementedError:
            print(name, "not done yet")
