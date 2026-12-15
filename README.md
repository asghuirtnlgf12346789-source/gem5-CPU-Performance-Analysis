# CPU Performance Analysis using gem5

## Project Overview

This project investigates the performance differences between In-Order and Out-of-Order CPU architectures using the gem5 simulator.

The main objective is to understand how instruction scheduling, execution order, and processor stalls affect overall CPU performance.

## Objectives

- Compare In-Order and Out-of-Order execution.
- Measure and analyze Cycles Per Instruction (CPI).
- Evaluate processor performance under different workloads.
- Understand the impact of instruction dependencies on execution efficiency.

## Benchmarks

- Branch operations
- Memory operations
- Integer operations
- Floating-point operations

## Tools and Environment

- gem5 Simulator
- Ubuntu Linux
- VMware
- Python
- Git and GitHub

## Performance Metrics

- Cycles Per Instruction (CPI)
- Total executed instructions
- Execution cycles

## Project Status

Simulation results, configuration files, and performance comparisons are documented in this repository.

## Experimental Results

- 16 simulation experiments
- Two ISAs: X86 and RISC-V
- Two CPU models: TimingSimpleCPU and DerivO3CPU
- Four C benchmarks
- Six performance graphs

## X86 Performance

![X86 CPI](analysis/graphs_x86/CPI.png)

## RISC-V Performance

![RISC-V CPI](analysis/graphs_riscv/CPI.png)

## Key Findings

The Out-of-Order CPU achieved lower CPI across all four benchmarks within both ISAs.

## Documentation

- [Simulation Commands](docs/simulation_commands.txt)
- [Compilation Commands](docs/compilation_commands.sh)
- [Troubleshooting](docs/troubleshooting.md)
- [Experimental Limitations](docs/limitations.md)


## Reproduce the Analysis

Run the following commands from the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 analysis/plot_results.py
python3 analysis/plot_results_x86.py
```

Full simulation requires a separate gem5 installation.
See the documented compilation and simulation commands.


## Technical Report

[View Technical Report (PDF)](docs/Technical_Report.pdf)
