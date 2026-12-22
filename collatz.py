#!/usr/bin/env nix-shell
#! nix-shell -i python3 -p python3 python3Packages.matplotlib

import matplotlib.pyplot as plt

values = [7]
while values[-1] != 1:
    n = values[-1]
    values.append(3 * n + 1 if n % 2 else n // 2)

steps = len(values) - 1
fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
ax.plot(range(steps + 1), values, "o-", color="#096b80")
ax.set(title=f"Collatz sequence · {values[0]} → 1 in {steps} steps",
       xlabel="Steps", ylabel="Value", xticks=range(steps + 1))
ax.grid(alpha=0.25)
fig.savefig("collatz.png", dpi=150)
print(f"{values[0]} reached 1 in {steps} steps. Saved collatz.png")
