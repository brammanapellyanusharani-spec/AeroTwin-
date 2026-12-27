
import torch
import torch.nn as nn

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


# 1. Create AeroTwin neural network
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


# 2. Load trained model
model = AeroTwinModel()

model.load_state_dict(
    torch.load(
        "aerotwin_model.pth",
        map_location="cpu",
        weights_only=True
    )
)

model.eval()


# 3. Create FastAPI application
app = FastAPI(title="AeroTwin Temperature Prediction API")


# 4. Allow React frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 5. Input data format
class PredictionInput(BaseModel):
    x: float = Field(ge=0, le=1)
    y: float = Field(ge=0, le=1)
    t: float = Field(ge=0, le=1)


# 6. Home endpoint
@app.get("/")
def home():
    return {
        "message": "AeroTwin Backend Running Successfully!"
    }


# 7. Health check
@app.get("/health")
def health():
    return {"status": "healthy"}


# 8. Temperature prediction endpoint
@app.post("/predict")
def predict(data: PredictionInput):

    input_tensor = torch.tensor(
        [[data.x, data.y, data.t]],
        dtype=torch.float32
    )

    with torch.no_grad():
        prediction = model(input_tensor).item()

    return {
        "x": data.x,
        "y": data.y,
        "time": data.t,
        "predicted_temperature": prediction
    }
