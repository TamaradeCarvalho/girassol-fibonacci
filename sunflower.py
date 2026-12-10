# 1. Import libraries

import numpy as np
import matplotlib.pyplot as plt

# 2. Create a square figure
fig, ax = plt.subplots(figsize=(6, 6))

# 3. Set a dark background (both the figure AND the plot area)
background_color = "#14321f"
fig.patch.set_facecolor(background_color)
ax.set_facecolor(background_color)

# 4. Calculate the seed positions
seed_color = "#f2b705"

# 4a. Number the seeds (n = 0, 1, 2, 3, ...)
num_seeds = 1000
n = np.arange(num_seeds)

# 4b. Angle of each seed (n × golden angle)
phi = (1 + np.sqrt(5)) / 2
golden_angle = 2 * np.pi / phi ** 2
#golden_angle = np.deg2rad(137.7) # EXPERIMENT: overrides the golden angle
angle = n * golden_angle

# 4c. Distance from the center (c × √n)
c = 1
radius = c * np.sqrt(n)
radius = c * n  # EXPERIMENT: linear distance instead of √n

# 4d. Convert angle + distance into x, y
x = radius * np.cos(angle)
y = radius * np.sin(angle)

# 5. Draw the seeds
ax.scatter(x, y, s=20, color=seed_color)

# 6. Keep proportions equal and hide the axes
ax.set_aspect("equal")
ax.axis("off")
limit = radius.max() * 1.05
ax.set_xlim(-limit, limit)
ax.set_ylim(-limit, limit)

# 7. Show the plot
ax.set_title(f"{np.rad2deg(golden_angle):.1f}°", color="white", fontsize=20)
plt.show()