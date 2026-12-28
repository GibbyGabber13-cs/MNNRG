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
    minE = min(epochloss)
    if(minE < 0):
        pos = False
    with open(script_dir / "FEC.txt", "a") as file:
        file.write(f"{str(minE)} \n")
        file.close()
    plt.figure()
    plt.plot(epochloss)
    if(pos == True):
        c = minE * 0.99
        while(c > 300):
            c = c - (c / 10)
        print(c)
        x = np.arange(len(epochloss))
        b, log_a = np.polyfit(x, np.log(epochloss - c), 1, w = (epochloss - c)*(epochloss - c))
        a = np.exp(log_a)
        y_aprox = a * np.exp(b * x) + c
        plt.plot(y_aprox)

    plt.xlabel("Epoch")
    plt.ylabel("Loss")
    plt.title("Training Loss per Epoch")
    training_results = script_dir / "training_results"
    training_results.mkdir(exist_ok=True)
    plt.savefig(training_results / epochlossFile.with_suffix(".png").name, dpi=300)
    plt.close()
for i in range(10):
    i += 1
    plot_epoch_loss(f"epoch_loss_{i}.txt") 
