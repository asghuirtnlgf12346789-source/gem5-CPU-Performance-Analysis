# Troubleshooting and Data Validation

## CPI Data Mismatch

The original plotting script used RISC-V results, while the extracted CPI values were from X86 experiments.

## Solution

- Verified the CPI values against the original statistics.
- Separated X86 and RISC-V plotting scripts.
- Created separate graph directories.
- Added architecture names to graph titles.
- Successfully regenerated both sets of graphs.
