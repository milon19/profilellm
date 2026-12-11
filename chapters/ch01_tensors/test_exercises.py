"""Checks for Chapter 1. Do not edit; fix exercises.py instead."""
import pytest
import torch

from journey import get_device

from . import exercises as ex


def test_ex1_last_column():
    out = ex.ex1_last_column()
    assert isinstance(out, torch.Tensor)
    assert out.tolist() == [5, 10, 15, 20]


def test_ex2_broadcast_shape():
    assert tuple(ex.ex2_broadcast_shape()) == (32, 8, 64)


def test_ex3_batched_matmul_shape():
    assert tuple(ex.ex3_batched_matmul_shape()) == (8, 10, 16)


def test_ex4_row_normalize():
    torch.manual_seed(1)
    t = torch.rand(5, 3) + 0.1
    out = ex.ex4_row_normalize(t)
    assert out.shape == (5, 3)
    assert torch.allclose(out.sum(dim=1), torch.ones(5))
    assert torch.allclose(out * t.sum(dim=1, keepdim=True), t)


@pytest.mark.parametrize("shape", [(4, 6), (2, 3, 5)])
def test_ex5_softmax_matches_torch(shape):
    torch.manual_seed(2)
    x = torch.randn(shape)
    assert torch.allclose(ex.ex5_softmax(x), torch.softmax(x, dim=-1), atol=1e-6)


def test_ex5_softmax_is_stable_for_big_numbers():
    x = torch.tensor([[1000.0, 1001.0, 1002.0]])
    out = ex.ex5_softmax(x)
    assert torch.isfinite(out).all(), "got inf/nan: did you subtract the max?"
    assert torch.allclose(out, torch.softmax(x, dim=-1), atol=1e-6)


def test_ex6_time_matmul():
    times = ex.ex6_time_matmul(n=256)
    assert "cpu_fp32" in times and times["cpu_fp32"] > 0
    if get_device() != "cpu":
        assert {"gpu_fp32", "gpu_fp16"} <= times.keys()
        assert all(v > 0 for v in times.values())
