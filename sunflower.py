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
num_seeds = 500
n = np.arange(num_seeds)

# 4b. Angle of each seed (n × golden angle)
phi = (1 + np.sqrt(5)) / 2
golden_angle = 2 * np.pi / phi ** 2
angle = n * golden_angle

# 4c. Distance from the center (c × √n)
c = 1
radius = c * np.sqrt(n)

# 4d. Convert angle + distance into x, y
x = radius * np.cos(angle)
y = radius * np.sin(angle)

# 5. Draw the seeds
ax.scatter(x, y, s=20, color=seed_color)

# 6. Keep proportions equal and hide the axes
ax.set_aspect("equal")
ax.axis("off")

# 7. Show the plot
plt.show()