def main(EPOCH_Len: int, batch_size: int, learning_rate: float, count: int) -> None:
    import torch
    import torch.nn as nn
    import numpy as np
    from torch.utils.data import Dataset, DataLoader
    import matplotlib.pyplot as plt     #data visualiser
    from datetime import datetime
    from pathlib import Path
    script_dir = Path(__file__).parent.resolve()
    #most tutorials dont have txt file data in there tutorials, copilot was used for building lines 8-24 resources linked in copiolot.txt
    class AdditionDataSet(Dataset):
        def __init__(self, input_file, output_file):    #input_file and output_file are both paths to the data, this may be replaced with one path to the file holding a single input and output file
            inputDelimiter = " "    #chooses the chariter that seperates the data in the input
            outputDelimiter = " "   #chooses the chariter that seperates the data in the output
            self.inputs = torch.tensor(
                np.loadtxt(input_file, delimiter = inputDelimiter, ndmin = 2),   #uses numpy to load the data in to a tensor array, ndmin=2 forces 2 sets of vectors to ensure it loads in to pytorch correctly
                dtype = torch.float32
            )
            self.outputs = torch.tensor(
                np.loadtxt(output_file, delimiter = outputDelimiter, ndmin = 2),   #uses numpy to load the data in to a tensor array, ndmin=2 forces 2 sets of vectors to ensure it loads in to pytorch correctly
                dtype = torch.float32
            )
            if(len(self.inputs) != len(self.outputs)):
                print(f"ERROR: input and output files have different lines. \n input : {len(self.inputs)} \n output : {len(self.outputs)}")
        def __len__(self):
            return len(self.inputs)
        def __getitem__(self, index):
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
                nn.Linear(10,10)
            )
        def forward(self, x):
            logits = self.layers(x)
            return logits

    def train(dataloader, model, loss_fn, optimizer, epochlossFile):
        size = len(dataloader.dataset)
        model.train()
        for batch, (X, y) in enumerate(dataloader):
            X, y = X.to(device), y.to(device)

            # Compute prediction error
            pred = model(X)
            loss = loss_fn(pred, y)

            # Backpropagation
            loss.backward()
            optimizer.step()
            optimizer.zero_grad()

            total_loss += loss.item() * len(X)

        epochloss = total_loss / size
        with open(script_dir/epochlossFile, "a") as file:
            file.write(f"{epochloss:>7f} \n")
            file.close()

            # if batch % 100 == 0:
            #     loss, current = loss.item(), (batch + 1) * len(X)
            #     with open(script_dir/epochlossFile, "a") as file:
            #         file.write(f"{loss:>7f} \n")
            #         file.close()
            #     print(f"loss: {loss:>7f}  [{current:>5d}/{size:>5d}]")

    def test(dataloader, model, loss_fn):
        size = len(dataloader.dataset)
        num_batches = len(dataloader)
        model.eval()
        test_loss, correct = 0, 0
        with torch.no_grad():
            for X, y in dataloader:
                X, y = X.to(device), y.to(device)
                pred = model(X)
                test_loss += loss_fn(pred, y).item()
                correct += (pred.argmax(1) == y).type(torch.float).sum().item()
        test_loss /= num_batches
        correct /= size
        print(f"Test Error: \n Accuracy: {(100*correct):>0.1f}%, Avg loss: {test_loss:>8f} \n")

    def saveWeights(model, t):
            with open(script_dir/f"MNNRG_Weights_{t}_{datetime.now().day}_{datetime.now().hour}_{datetime.now().minute }_{ datetime.now().second}", "w") as file:
                    for name, parameter in model.named_parameters():
                        file.write(f"{name}: \n")
                        file.write(str(parameter.detach().cpu().numpy()))
                        file.write("\n \n")
    model = NeuralNetowrk().to(device)
    epochlossFile = f"epoch_loss_{count}.txt"
    loss_fn = nn.MSELoss()
    optimizer = torch.optim.SGD(model.parameters(), learning_rate)
    with open(script_dir/epochlossFile, "w") as file:
        pass
    with open(script_dir/epochlossFile, "a") as file:
        file.write(f"{datetime.now()} \n")
    # Compact numbers only (e.g., '20261218191500')
    print(model)
    training_input_path = script_dir/"Data_Sets"/"Encoded_INPUT_Dataset.txt"
    training_output_path = script_dir/"Data_Sets"/"Encoded_OUTPUT_Dataset.txt"
    addiTrainDataset = AdditionDataSet(training_input_path, training_output_path)

    train_dataloader = DataLoader(addiTrainDataset, batch_size, shuffle = True)    #this loads it as the training set for the network
    epochs = EPOCH_Len
    for t in range(epochs):
        #saveWeights(model, t)
        print(f"Epoch {t+1}\n-------------------------------")
        train(train_dataloader, model, loss_fn, optimizer, epochlossFile)
        #test(test_dataloader, model, loss_fn)
    print("Done!")
if __name__ == "__main__":
    main()