# contact-rich-panda

Contact-rich manipulation on a 7-DOF Franka Panda in MuJoCo: force-controlled
surface following and peg insertion, comparing Cartesian impedance control,
SAC, and residual SAC. Includes a Soft Actor-Critic implementation written
from scratch in PyTorch.

> **Status:** work in progress (started November 2026). Nothing here is a
> final result yet.

## Goals

- **P0 – Foundations:** implement SAC (replay buffer, twin critics,
  tanh-Gaussian policy, automatic temperature) and validate it on
  Pendulum-v1 and against Stable-Baselines3.
- **P1 – Contact-rich manipulation:**
  - Stage A: surface following with force control.
  - Stage B: peg-in-hole insertion with a clearance sweep.
  - Methods compared: impedance-control baseline vs. SAC vs. residual SAC.
  - Robustness: domain randomization, held-out physical parameters,
    multiple seeds with confidence intervals.

## Setup

Developed on Windows with Python 3.12 and an NVIDIA RTX 2070.

1. Create and activate a virtual environment:
   ```
   py -V:3.12 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```
   python -m pip install -r requirements.txt
   ```
   Note: `requirements.txt` pulls PyTorch from the CUDA 13.2 index. If you
   have no NVIDIA GPU, install the CPU build of PyTorch from pytorch.org
   first and remove the `torch` pin.

## Repository structure

To be filled in as the code is added.

## Results

TBD.

## Failure analysis

TBD.

## References

- Haarnoja et al., *Soft Actor-Critic Algorithms and Applications*, 2018
  (arXiv:1812.05905).