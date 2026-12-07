# 1. Import libraries

import numpy as np
import matplotlib.pyplot as plt

# 2. Create a square figure
fig, ax = plt.subplots(figsize=(6, 6))

# 3. Set a dark background (both the figure AND the plot area)
background_color = "#14321f"
fig.patch.set_facecolor(background_color)
ax.set_facecolor(background_color)

# 4. Draw a golden dot at the center (0, 0)
seed_color = "#f2b705"
ax.scatter(0, 0, s=200, color= seed_color)

# 5. Keep proportions equal and hide the axes
ax.set_aspect("equal")
ax.axis("off")

# 6. Show the plot
plt.show()