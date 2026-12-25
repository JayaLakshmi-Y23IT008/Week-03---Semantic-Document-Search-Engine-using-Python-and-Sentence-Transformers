
import matplotlib.pyplot as plt
import numpy as np
import os

# Three two-dimensional vectors
query = np.array([1, 0])

vectors = {
    "V1": np.array([1, 0]),
    "V2": np.array([0.8, 0.2]),
    "V3": np.array([0, 1])
}

os.makedirs("outputs", exist_ok=True)

plt.figure(figsize=(8, 6))

# Plot query vector
plt.quiver(
    0, 0, query[0], query[1],
    angles="xy", scale_units="xy", scale=1,
    label="Query"
)

# Plot document vectors
for name, vector in vectors.items():

    plt.quiver(
        0, 0, vector[0], vector[1],
        angles="xy", scale_units="xy", scale=1,
        label=name
    )

    plt.text(
        vector[0] + 0.03,
        vector[1] + 0.03,
        name
    )

plt.xlim(-0.2, 1.3)
plt.ylim(-0.2, 1.3)

plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Two-Dimensional Vector Space")
plt.grid(True)
plt.legend()

plt.savefig(
    "outputs/vector_space.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Vector visualization saved to outputs/vector_space.png")
