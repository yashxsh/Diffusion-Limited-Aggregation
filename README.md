# Multi-Particle Diffusion-Limited Aggregation (DLA)

A Python simulation of 2D Diffusion-Limited Aggregation on a square lattice. It starts with a bath of random walkers scattered across the grid and lets them diffuse until they hit and stick to a growing central cluster.

Along with the basic cluster generator, the repo includes an arrival-time heatmap to visualize how the branches grow outward and an analysis script that tracks area coverage and estimates the fractal dimension $D_f$.

## How it works

- **Grid:** $200 \times 200$ 2D lattice with a single seed fixed at the center $(100, 100)$.
- **Walkers:** $4000$ particles (10% initial density) placed uniformly at random across the grid.
- **Diffusion:** Over $5000$ steps, each active particle takes a random step with $\Delta x, \Delta y \in \{-1, 0, 1\}$ and periodic boundary conditions.
- **Aggregation:** Whenever a walker enters the $3 \times 3$ neighborhood of an already occupied site, it freezes in place and becomes part of the cluster.

## Files

- `DLA.py` — Basic boolean-grid simulation that runs the random walk and plots the final cluster.
- `DLA_heatmap.py` — Uses an integer grid to record the exact time step when each site sticks, plotting the growth history as a color-coded heatmap.
- `analysis.py` — Tracks the occupied area fraction at every step, computes the radial mass distribution $M(r)$ from the seed, and fits the fractal dimension $D_f$.

## Results

### Basic cluster (`DLA.py`)

![Basic multi-particle DLA cluster](Figure_1_dla.png)

*A typical run captures roughly 3800–3900 of the 4000 walkers within 5000 steps (3844 sites shown above).*

### Growth history (`DLA_heatmap.py`)

![DLA arrival-step heatmap](Figure_2_dla_heatmap.png)

Coloring each site by its arrival step makes the screening effect easy to see: darker regions near the center form early, while late-arriving walkers (orange and yellow) get caught by the outer tips before they can diffuse deep into the inner gaps.

### Area fraction & fractal dimension (`analysis.py`)

For the analyzed run below (3912 sites), the cluster starts growing slowly while the seed is small, speeds up as the branching perimeter expands, and levels off just below $0.10$ as the initial 10% pool of free particles gets used up.

![Analyzed DLA cluster](analysed_fig_3.png)

![Occupied area fraction over time](<occuiped area fraction3.png>)

To estimate the fractal dimension $D_f$, I counted the number of occupied sites $M(r)$ within Euclidean radius $r$ of the center and fit the power law:

$$M(r) \propto r^{D_f}$$

Fitting on a log–log scale over the intermediate range $10 \le r \le 60$ (avoiding lattice effects near the seed and edge effects near the boundary) gives **$D_f \approx 1.72$**, right in line with the standard 2D DLA value of $\approx 1.71$.

![Mass-radius log-log fit for fractal dimension](Df_3.png)
