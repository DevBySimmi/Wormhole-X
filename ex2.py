import numpy as np
import matplotlib.pyplot as plt
from sympy import symbols, Matrix
from mpl_toolkits.mplot3d import Axes3D

# ==========================================
# SCI-FI WORMHOLE VISUALIZATION
# ==========================================

# Parameters
l = np.linspace(-5, 5, 200)
phi = np.linspace(0, 2 * np.pi, 200)

L, PHI = np.meshgrid(l, phi)

# Wormhole throat radius
b0 = 1.0

# ==========================================
# Wormhole Embedding Function
# ==========================================
Z = np.sqrt(L**2 + b0**2)

# Convert to cylindrical coordinates
X = L * np.cos(PHI)
Y = L * np.sin(PHI)

# ==========================================
# Simplified Metric Tensor
# ==========================================
l_sym = symbols('l')

g_tt = -1
g_ll = 1
g_phiphi = b0**2 + l_sym**2

metric = Matrix([
    [g_tt, 0, 0],
    [0, g_ll, 0],
    [0, 0, g_phiphi]
])

print("Metric Tensor:")
print(metric)

# ==========================================
# Create Figure
# ==========================================
plt.style.use("dark_background")

fig = plt.figure(figsize=(12, 9))
ax = fig.add_subplot(111, projection='3d')

# ==========================================
# Wormhole Surface
# ==========================================
surface = ax.plot_surface(
    X,
    Y,
    Z,
    cmap='plasma',
    edgecolor='none',
    alpha=0.95
)

# ==========================================
# Add Cosmic Stars
# ==========================================
stars_x = np.random.uniform(-6, 6, 200)
stars_y = np.random.uniform(-6, 6, 200)
stars_z = np.random.uniform(0, 8, 200)

ax.scatter(
    stars_x,
    stars_y,
    stars_z,
    color='white',
    s=2
)

# ==========================================
# Labels & Title
# ==========================================
ax.set_title(
    "Interstellar Wormhole Simulation",
    fontsize=18,
    color='cyan'
)

ax.set_xlabel("X Dimension", color='white')
ax.set_ylabel("Y Dimension", color='white')
ax.set_zlabel("Space Curvature", color='white')

# ==========================================
# Background Styling
# ==========================================
ax.set_facecolor("black")

# Remove pane colors for cleaner space look
ax.xaxis.pane.fill = False
ax.yaxis.pane.fill = False
ax.zaxis.pane.fill = False

# Grid styling
ax.grid(True)

# ==========================================
# Add Text Information
# ==========================================
ax.text2D(
    0.02,
    0.95,
    "Traversable Wormhole Visualization",
    transform=ax.transAxes,
    color="lime",
    fontsize=10
)

# ==========================================
# Viewing Angle
# ==========================================
ax.view_init(elev=30, azim=45)

# ==========================================
# Show Plot
# ==========================================
plt.show()