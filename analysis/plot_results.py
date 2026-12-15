from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

B = ["branchy", "memory", "integer", "floating"]
C = ["timing", "o3"]
L = ["In-Order", "Out-of-Order"]

def read(b, c):
    d = {}
    p = Path(f"results/results_riscv_{b}_{c}/stats.txt")
    for line in p.read_text().splitlines():
        s = line.split()
        if len(s) >= 2:
            try:
                d[s[0]] = float(s[1])
            except ValueError:
                pass
    return d

D = {(b,c): read(b,c) for b in B for c in C}
Path("analysis/graphs_riscv").mkdir(exist_ok=True)

def chart(labels, values, legends, title, ylabel, name):
    x = np.arange(len(labels))
    w = 0.8 / len(values)
    fig, ax = plt.subplots(figsize=(12,6))
    for i, v in enumerate(values):
        ax.bar(x+(i-(len(values)-1)/2)*w,
               v, w, label=legends[i])
    ax.set_xticks(x, labels)
    ax.set_title("RISC-V - " + title)
    ax.set_ylabel(ylabel)
    ax.legend()
    fig.tight_layout()
    fig.savefig("analysis/graphs_riscv/"+name+".png", dpi=300)
    plt.close(fig)

chart(B, [[D[b,c]["system.cpu.cpi"]
          for b in B] for c in C],
      L, "CPI Comparison", "CPI", "CPI")

types = ["IntAlu","FloatAdd","MemRead","MemWrite"]
prefix = "system.cpu.commitStats0.committedInstType::"

chart([b+"\n"+t for b in B for t in types],
      [[100*D[b,c][prefix+t]/D[b,c]["simInsts"]
        for b in B for t in types] for c in C],
      L, "Instruction Mix", "Percentage (%)",
      "Instruction_Mix")

stalls = ["rename.IQFullEvents",
          "rename.ROBFullEvents",
          "iew.lsqFullEvents"]

chart(B, [[D[b,"o3"]["system.cpu."+s]
          for b in B] for s in stalls],
      ["IQ Full", "ROB Full", "LSQ Full"],
      "O3 Structural Hazards", "Events", "Stalls")

print("All graphs saved successfully")

key = "system.cpu.commitStats0.committedControl::IsCondControl"

for b in B:
    for c in C:
        d = D[b,c]
        d[prefix+"CondBranch"] = d[key]
        print(b, c, "Branch Spacing:",
              (d["simInsts"]-d[key])/d[key])

types.append("CondBranch")

chart([b+"\n"+t for b in B for t in types],
      [[100*D[b,c][prefix+t]/D[b,c]["simInsts"]
        for b in B for t in types] for c in C],
      L, "Instruction Mix", "Percentage (%)",
      "Instruction_Mix")
