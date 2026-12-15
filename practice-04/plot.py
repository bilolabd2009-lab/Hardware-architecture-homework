import os
import pandas as pd
import matplotlib.pyplot as plt

base = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(base, "data.csv"))
t = df["time_ms"] / 1000

fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(10, 6))
ax1.plot(t, df["voltage"], label="Напряжение, В")
ax1.axhline(3.0, color="red", linestyle="--", label="Порог 3.0 В")
ax1.set_ylabel("U, В")
ax1.legend()
ax1.grid(True)

ax2.step(t, df["sensor_ok"], where="post", label="sensor_ok", linewidth=4, alpha=0.5)
ax2.step(t, df["alarm"], where="post", label="alarm")
ax2.set_xlabel("Время, с")
ax2.set_ylabel("Состояние")
ax2.set_yticks([0, 1])
ax2.legend()
ax2.grid(True)

plt.tight_layout()
plt.savefig(os.path.join(base, "graph.png"), dpi=150)
plt.show()
