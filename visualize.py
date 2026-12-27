
# AEROTWIN - Temperature Heatmap Visualization

import torch
import torch.nn as nn
import numpy as np
import matplotlib.pyplot as plt

# 1. Recreate the trained neural network
class AeroTwinModel(nn.Module):

    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(
            nn.Linear(3, 32),
            nn.Tanh(),
            nn.Linear(32, 32),
            nn.Tanh(),
            nn.Linear(32, 1)
        )

    def forward(self, x):
        return self.network(x)


# 2. Load the trained model
model = AeroTwinModel()

model.load_state_dict(
    torch.load("aerotwin_model.pth", map_location="cpu",
               weights_only=True)
)

model.eval()

# 3. Create turbine blade positions
x = np.linspace(0, 1, 100)
y = np.linspace(0, 1, 100)

X, Y = np.meshgrid(x, y)

# 4. Select a time
time = 0.5

T = np.full_like(X, time)

# 5. Prepare inputs for AI
inputs = np.column_stack((
    X.ravel(),
    Y.ravel(),
    T.ravel()
))

inputs = torch.tensor(
    inputs, dtype=torch.float32
)

# 6. Predict temperatures
with torch.no_grad():
    predictions = model(inputs)

temperature = predictions.numpy().reshape(X.shape)

# 7. Display temperature heatmap
plt.figure(figsize=(8, 6))

plt.contourf(
    X, Y, temperature,
    levels=50,
    cmap="jet"
)

plt.colorbar(label="Predicted Temperature (normalized)")

plt.xlabel("X Position")
plt.ylabel("Y Position")

plt.title("AeroTwin - Temperature Distribution")

plt.savefig("temperature_heatmap.png", dpi=300)

plt.show()

print("Heatmap created successfully!")
print("Minimum temperature:", temperature.min())
print("Maximum temperature:", temperature.max())
print("Saved as temperature_heatmap.png")
