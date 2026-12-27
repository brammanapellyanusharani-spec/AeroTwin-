
import torch
import numpy as np
import matplotlib
import scipy

print("===== AEROTWIN LIBRARY CHECK =====")

print("PyTorch:", torch.__version__)
print("NumPy:", np.__version__)
print("Matplotlib:", matplotlib.__version__)
print("SciPy:", scipy.__version__)

# Test AI calculation
x = torch.tensor([10.0, 20.0, 30.0])
print("PyTorch calculation:", x.mean().item())

# Test temperature calculation
temperatures = np.array([100, 200, 300])
print("Average temperature:", np.mean(temperatures))

print("All library tests completed!")
