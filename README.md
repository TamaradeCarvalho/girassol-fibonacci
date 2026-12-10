# Fibonacci Sunflower

A sunflower that grows seed by seed, drawn with Python, using the **golden angle** and a bit of **calculus**.

![Complete sunflower](images/11_complete_sunflower.png)

## The idea

The seeds in a sunflower head are arranged in spirals, and the number of spirals you can count is usually a Fibonacci number (21, 34, 55…). This project rebuilds that pattern with code, from two simple rules:

- **Angle:** each new seed turns by the **golden angle** (≈ 137.5°) compared with the previous one
- **Distance:** seed number `n` sits at a distance `c·√n` from the center

The golden angle comes from the golden ratio φ:

```
φ = (1 + √5) / 2 ≈ 1.618
golden angle = 360° / φ² ≈ 137.5°
```

The flower also has **34 petals**, another Fibonacci number.

## Why 137.5°? Angle experiments

Changing the angle by a fraction of a degree breaks the pattern:

| 90° | 120° | 180° |
|:---:|:---:|:---:|
| ![90 degrees](images/03_angle_90.png) | ![120 degrees](images/04_angle_120.png) | ![180 degrees](images/05_angle_180.png) |
| 4 straight lines | 3 straight lines | 2 straight lines |

| 137.3° | 137.7° | 137.5° (golden angle) |
|:---:|:---:|:---:|
| ![137.3 degrees](images/06_angle_137.3.png) | ![137.7 degrees](images/07_angle_137.7.png) | ![golden angle](images/08_golden_angle.png) |
| spiral arms with gaps | more, thinner arms | evenly filled |

When the angle is a simple fraction of a full turn (1/4, 1/3, 1/2), seeds keep landing in the same directions and form straight lines. Close to the golden angle, small errors add up seed after seed and create spiral arms. The golden angle never settles into a repeating pattern, so the seeds fill the space evenly.

## Why √n? A bit of calculus

The area of the circle that holds the first `n` seeds is `A = π·r²`.

| Distance | Area | Derivative dA/dn | Result |
|---|---|---|---|
| `r = c·√n` | `π·c²·n` | `π·c²` (constant) | every seed gets the same space |
| `r = c·n` | `π·c²·n²` | `2π·c²·n` (grows) | crowded center, gaps at the edge |

With `√n`, each new seed gets exactly the same amount of space, so the seed head stays uniform.

![Linear radius experiment](images/09_linear_radius.png)

## How it's built

- **NumPy** computes the position of all 1000 seeds at once, without loops
- **Matplotlib** draws everything:
  - `scatter` with a custom colormap (dark brown center → gold edge)
  - `Ellipse` patches for two layers of petals
  - `Polygon` patches for leaves with veins and two-tone shading
  - `FuncAnimation` to make the seed head grow

## How to run it

```bash
python -m venv .venv
source .venv/bin/activate
pip install numpy matplotlib
python sunflower.py
```

## What I learned

- Vectorized math with NumPy
- Polar to Cartesian coordinates (`x = r·cos θ`, `y = r·sin θ`)
- Matplotlib scatter plots, colormaps, patches and animation
- Writing my own functions and reading tracebacks to debug
- Version control with Git and GitHub

## About me

I'm a virologist moving into tech, and I document the journey on TikTok as **Debuggingme**.
