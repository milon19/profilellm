"""Pick the best available device: Apple GPU (mps), NVIDIA GPU (cuda), or CPU."""
import torch


def get_device() -> str:
    if torch.backends.mps.is_available():
        return "mps"
    if torch.cuda.is_available():
        return "cuda"
    return "cpu"


def sync(device: str) -> None:
    """Wait for queued GPU work to finish (needed before reading a timer)."""
    if device == "mps":
        torch.mps.synchronize()
    elif device == "cuda":
        torch.cuda.synchronize()
