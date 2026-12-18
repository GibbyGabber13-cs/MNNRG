import torch
import torch.nn as nn
import numpy as np
from torch.utils.data import Dataset, DataLoader

import matplotlib.pyplot as plt     #data visualiser
#most tutorials dont have txt file data in there tutorials, copilot was used for building lines 8-24 resources linked in copiolot.txt
class AdditionDataSet(Dataset):
    def __init__(self, input_file, output_file):    #input_file and output_file are both paths to the data, this may be replaced with one path to the file holding a single input and output file
        inputDelimiter = " "    #chooses the chariter that seperates the data in the input
        outputDelimiter = " "   #chooses the chariter that seperates the data in the output
        self.inputs = torch.tensor(
            np.loadtxt(input_file, delimiter = inputDelimiter, ndmin = 2),   #uses numpy to load the data in to a tensor array, ndmin=2 forces 2 sets of vectors to ensure it loads in to pytorch correctly
            dtype = torch.uint8
        )
        self.outputs = torch.tensor(
            np.loadtxt(output_file, delimiter = outputDelimiter, ndmin = 2),   #uses numpy to load the data in to a tensor array, ndmin=2 forces 2 sets of vectors to ensure it loads in to pytorch correctly
            dtype = torch.float32
        )
        if(len(self.inputs) != len(self.outputs)):
            print(f"ERROR: input and output files have different lines. \n input : {len(self.inputs)} \n output : {len(self.outputs)}")
    def __len__(self):
        return len(self.inputs)
    def __getitem(self, index):
        return self.inputs[index], self.outputs[index]

device = torch.accelerator.current_accelerator().type if torch.accelerator.is_available() else "cpu"
print(f"loading model on : {device}")

class NeuralNetowrk(nn.Module):
    def __init__(self):
        super().__init__()  #initialises all nnModule machinery to the class
        #originally called self.linear_relu_stack but layers is easyer to understand
        self.layers = nn.Sequential(
            nn.Linear(10,10),
            nn.ReLU(),
            nn.Linear(10,300)
        )
    def forward(self, x):
        logits = self.layers(x)
        return logits
model = NeuralNetowrk().to(device)
print(model)
input_path = "input.txt"
output_path = "output.txt"
addiTrainDataset = AdditionDataSet(input_path, output_path)
train_dataloader = DataLoader(addiTrainDataset, batch_size = 64, shuffle = True)    #this loads it as the training set for the network
