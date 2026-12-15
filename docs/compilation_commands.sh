mkdir -p benchmarks/riscv
for b in branchy memory integer floating; do
    gcc -O0 -static benchmarks/$b.c -o benchmarks/$b
    riscv64-linux-gnu-gcc -O2 -static -fno-tree-vectorize benchmarks/$b.c -o benchmarks/riscv/$b
done
