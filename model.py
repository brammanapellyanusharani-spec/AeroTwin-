
# AEROTWIN - Temperature Prediction AI
# Week 1: Basic PyTorch Neural Network

import torch
import torch.nn as nn
import numpy as np
import matplotlib.pyplot as plt

# 1. Create sample training data
np.random.seed(42)

x = np.random.rand(5000, 1)
y = np.random.rand(5000, 1)
t = np.random.rand(5000, 1)

# 2. Calculate sample temperatures
# Simplified mathematical heat distribution
alpha = 0.1

temperature = (
    np.exp(-2 * alpha * np.pi**2 * t)
    * np.sin(np.pi * x)
    * np.sin(np.pi * y)
)

# 3. Combine inputs
inputs = np.concatenate((x, y, t), axis=1)

# Convert data into PyTorch tensors
X = torch.tensor(inputs, dtype=torch.float32)
Y = torch.tensor(temperature, dtype=torch.float32)


# 4. Create neural network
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


# 5. Create model
model = AeroTwinModel()

# 6. Set training tools
loss_function = nn.MSELoss()
optimizer = torch.optim.Adam(
    model.parameters(), lr=0.001
)

# 7. Train the model
for epoch in range(2000):

    prediction = model(X)

    loss = loss_function(prediction, Y)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if (epoch + 1) % 500 == 0:
        print(
            "Epoch:", epoch + 1,
            "Loss:", round(loss.item(), 6)
        )


# 8. Test with new coordinates
test = torch.tensor(
    [[0.2, 0.4, 0.5]],
    dtype=torch.float32
)

model.eval()

with torch.no_grad():
    result = model(test)

print("\nAEROTWIN PREDICTION")
print("X position: 0.2")
print("Y position: 0.4")
print("Time: 0.5")
print("Predicted temperature:", result.item())


# 9. Save trained model
torch.save(model.state_dict(), "aerotwin_model.pth")

print("\nModel saved successfully!")
