# 1. Import libraries

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Ellipse
from matplotlib.patches import Ellipse, Rectangle

# 2. Create a square figure
fig, ax = plt.subplots(figsize=(5.4, 9.6))

# 3. Set a dark background (both the figure AND the plot area)
background_color = "#9fd3ee"
fig.patch.set_facecolor(background_color)
ax.set_facecolor(background_color)

# 4. Calculate the seed positions
seed_color = "#f2b705"
sunflower_cmap = LinearSegmentedColormap.from_list(
    "sunflower", ["#3b1a08", "#c2410c", "#f2b705"]
)

# 4a. Number the seeds (n = 0, 1, 2, 3, ...)
num_seeds = 1000
n = np.arange(1, num_seeds + 1)

# 4b. Angle of each seed (n × golden angle)
phi = (1 + np.sqrt(5)) / 2
golden_angle = 2 * np.pi / phi ** 2
#golden_angle = np.deg2rad(137.7) # EXPERIMENT: overrides the golden angle
angle = n * golden_angle

# 4c. Distance from the center (c × √n)
c = 1
radius = c * np.sqrt(n)
#radius = c * n  # EXPERIMENT: linear distance instead of √n

# 4d. Convert angle + distance into x, y
x = radius * np.cos(angle)
y = radius * np.sin(angle)

# 4e. Petal settings
num_petals = 34                        # a Fibonacci number!
head_radius = radius.max()             # edge of the seed head
petal_length = head_radius * 0.7
petal_width = head_radius * 0.22
petal_color = "#f2b705"
limit = (head_radius + petal_length) * 1.1

# 5. Draw the back petals, the front petals, then the seeds
# Stem
stem_color = "#3f7d32"
stem_width = head_radius * 0.10
stem_bottom = -2.5 * limit

stem = Rectangle(
    (-stem_width / 2, stem_bottom),
    stem_width,
    -stem_bottom - head_radius,
    facecolor=stem_color,
    edgecolor="#2a5622",
    linewidth=1.5,
    zorder=0,
)
ax.add_patch(stem)

back_petal_color = "#d99a00"

for k in range(num_petals):
    petal_angle = (k + 0.5) * 2 * np.pi / num_petals
    distance = head_radius + petal_length * 0.35
    petal_x = distance * np.cos(petal_angle)
    petal_y = distance * np.sin(petal_angle)

    petal = Ellipse(
        (petal_x, petal_y),
        width=petal_length * 1.05,
        height=petal_width,
        angle=np.rad2deg(petal_angle),
        facecolor=back_petal_color,
        edgecolor="#9a6a00",
        linewidth=1.5,
    )
    ax.add_patch(petal)

for k in range(num_petals):
    petal_angle = k * 2 * np.pi / num_petals
    distance = head_radius + petal_length * 0.35
    petal_x = distance * np.cos(petal_angle)
    petal_y = distance * np.sin(petal_angle)

    petal = Ellipse(
        (petal_x, petal_y),
        width=petal_length,
        height=petal_width,
        angle=np.rad2deg(petal_angle),
        facecolor=petal_color,
        edgecolor="#b07c00",
        linewidth=1.5,
    )
    ax.add_patch(petal)

seeds = ax.scatter(x, y, s=20, c=n, cmap=sunflower_cmap, zorder=3)

# 5b. Update function: shows only the first `frame` seeds
def update(frame):
    seeds.set_offsets(np.column_stack((x[:frame], y[:frame])))
    seeds.set_array(n[:frame])
    return seeds,

# 6. Keep proportions equal and hide the axes
ax.set_aspect("equal")
ax.axis("off")
limit = (head_radius + petal_length) * 1.1
ax.set_xlim(-limit, limit)
ax.set_ylim(-2.5 * limit, 1.05 * limit)

# 7. Show the plot
ax.set_title(f"{np.rad2deg(golden_angle):.1f}°", color="#1c1c1c", fontsize=20)
# 7. Animate and show the plot
anim = FuncAnimation(
    fig,
    update,
    frames=range(0, num_seeds + 1, 5),
    interval=20,
    blit=True,
    repeat_delay=2000,
)
plt.show()