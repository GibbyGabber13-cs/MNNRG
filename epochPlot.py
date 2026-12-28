import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
script_dir = Path(__file__).parent.resolve()
def plot_epoch_loss(epochlossFile):
    pos = True
    epochlossFile = script_dir / Path(epochlossFile)
    if not epochlossFile.exists():
        print(f"ERROR: {epochlossFile} does not exist")
        return
    epochloss = np.loadtxt(epochlossFile, skiprows=1)
    if(min(epochloss) < 0):
        pos = False
    with open(script_dir / "FEC.txt", "a") as file:
        file.write(f"{str(epochloss[-1])} \n")
        file.close()
    plt.figure()
    plt.plot(epochloss)
    if(pos == True):
        x = np.arange(len(epochloss))
        b, log_a = np.polyfit(x, np.log(epochloss), 1)
        a = np.exp(log_a)
        y_aprox = a * np.exp(b * x)
        plt.plot(y_aprox)
    plt.xlabel("Epoch")
    plt.ylabel("Loss")
    plt.title("Training Loss per Epoch")
    training_results = script_dir / "training_results"
    training_results.mkdir(exist_ok=True)
    plt.savefig(training_results / epochlossFile.with_suffix(".png").name, dpi=300)
    plt.close()
plot_epoch_loss("epoch_loss_9.txt")
