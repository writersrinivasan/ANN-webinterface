import torch
import torch.nn as nn

class SimpleANN(nn.Module):
    def __init__(self, input_size=10, hidden_size=20, output_size=1):
        super(SimpleANN, self).__init__()
        # Deterministic seed for weight initialization if needed externally, 
        # but here we rely on global seed or just standard init.
        
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.relu = nn.ReLU()
        self.output_layer = nn.Linear(hidden_size, output_size)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        out = self.fc1(x)
        out = self.relu(out)
        out = self.output_layer(out)
        out = self.sigmoid(out)
        return out
