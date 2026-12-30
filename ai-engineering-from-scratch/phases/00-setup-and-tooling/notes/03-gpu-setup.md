# 00/03 CPU, GPU and CUDA

Lesson: [docs/en.md](../03-gpu-setup-and-cloud/docs/en.md) · Status: covered · Terms: [GLOSSARY](../../../notes/GLOSSARY.md)

## Problem

Training a model means doing a huge number of small multiplications and additions.
Doing them one after another takes too long, so we use a chip that does many at once.

## CPU and GPU

- **CPU**: a few powerful cores. Good at varied work with many steps and decisions.
- **GPU**: many simple calculators in groups. A group applies the same instruction to different numbers at the same time.

The GPU only helps when the calculations are **independent**, meaning none needs the answer of another.

- Add 1 to a million numbers: independent, good for a GPU.
- Each step uses the previous result: dependent, better on a CPU.

## CUDA, Metal and MPS

A GPU needs software before my code can use it.

```
my Python code
      |
   PyTorch            (Python library: "multiply these on the GPU")
      |
CUDA   or   MPS       (NVIDIA GPU   or   Apple GPU)
      |
     GPU
```

- **CUDA**: NVIDIA's drivers, tools and libraries. Works only on NVIDIA GPUs.
- **Metal**: Apple's equivalent. **MPS** is the part of it PyTorch uses.
- My Mac (M4) has no CUDA. Where a lesson says `"cuda"`, I use `"mps"`.

## Memory

- An NVIDIA card has its own memory, called **VRAM**. Data is copied there first.
- My Mac has **unified memory**: the CPU and GPU share the same 16 GB.

Lesson's rule of thumb (we did not practise this): a model stored in 16-bit numbers needs about 2 bytes per parameter.
So 1 billion parameters need about 2 GB, before anything else the program uses.

## Setup cost

```
total = setup time + working time
```

Example with made-up numbers: GPU setup is 1,000, and it does 1,000 sums at once. The CPU has no setup and does 1 at a time.

| Sums | CPU | GPU | Winner |
|---|---|---|---|
| 10 | 0 + 10 = 10 | 1,000 + 1 = 1,001 | CPU |
| 1,000,000 | 0 + 1,000,000 = 1,000,000 | 1,000 + 1,000 = 2,000 | GPU |

A GPU is worth using when the calculations are independent **and** there are enough of them to outweigh the setup.

## Real timings on this Mac

Multiplying two grids of numbers with [03-gpu-timing.py](03-gpu-timing.py). The tutor ran this; I have not run it myself.

| Grid | CPU | GPU | Winner | My guess |
|---|---|---|---|---|
| 10 x 10 | 0.001 ms | 0.326 ms | CPU | CPU |
| 100 x 100 | 0.006 ms | 0.295 ms | CPU | GPU |
| 1000 x 1000 | 1.023 ms | 1.589 ms | CPU | GPU |
| 4000 x 4000 | 68.120 ms | 51.863 ms | GPU | GPU |

- From 10 x 10 to 100 x 100 the GPU time hardly changes. Most of it is setup.
- The made-up numbers were unfair to the CPU. A real CPU does far more than 1 sum at a time, so the GPU needs a bigger job before it wins.
- These are for my Mac only. A large NVIDIA GPU can win by much more.

To run it (from the course folder, after `source .venv/bin/activate` and `uv pip install torch`):
`python phases/00-setup-and-tooling/notes/03-gpu-timing.py`

## What I got wrong, then fixed

- I said the GPU would win for 10 sums, because many work at once. Setup costs more than it saves.
- I thought setup grows with the number of sums. In this model it is fixed.

## Homework (optional)

1. **Warm-up:** in one sentence each, what are a CPU, a GPU, CUDA and MPS?
2. **Application:** run the script, then add sizes between 1000 and 4000. Where does the GPU start to win?
3. **Stretch:** using 2 bytes per parameter, could a model with 7 billion parameters fit on my 16 GB Mac? What else needs memory?

## Questions I still have

- (add here)
