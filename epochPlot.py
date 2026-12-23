import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
script_dir = Path(__file__).parent.resolve()
def plot_epoch_loss(epochlossFile):
    epochlossFile = script_dir / Path(epochlossFile)
    if not epochlossFile.exists():
        print(f"ERROR: {epochlossFile} does not exist")
        return
    epochloss = np.loadtxt(epochlossFile, skiprows=1)
    plt.plot(epochloss)
    plt.xlabel("Epoch")
    plt.ylabel("Loss")
    plt.title("Training Loss per Epoch")
    plt.show()
plot_epoch_loss("epoch_loss_9.txt")
