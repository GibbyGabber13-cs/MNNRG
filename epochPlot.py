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
    x = np.arange(len(epochloss))
    mask = epochloss <= 8000
    plt.plot(x[mask], epochloss[mask])
    if(pos == True):
        if(minE < 300): #tamps down error rates from newer sets
            c = minE * 0.99
        else:
            c = 0
        # while(c > 300):
        #     c = c - (c / 10)
        # print(c)
        b, log_a = np.polyfit(x[mask], np.log(epochloss[mask] - c), 1, w = (epochloss[mask] - c)**np.e)
        a = np.exp(log_a)
        y_aprox = a * np.exp(b * x) + c
        plt.plot(y_aprox)
        deriv = np.gradient(y_aprox, x)
        epochAve = 0
        c = 0
        for i in range(len(x[mask])):
            if(abs(deriv[i]) < 1):
                epochAve += (epochloss[i] - y_aprox[i])
                c += 1
        epochAve = epochAve / c
        with open(script_dir / "noise.txt", "a") as file:
            file.write(f"{str(epochAve)} \n")
        # print(epochAve)
        

    plt.xlabel("Epoch")
    plt.ylabel("Loss")
    plt.title("Training Loss per Epoch")
    training_results = script_dir / "training_results"
    training_results.mkdir(exist_ok=True)
    plt.savefig(training_results / epochlossFile.with_suffix(".png").name, dpi=300)
    plt.close()
for i in range(20):
    i += 1
    plot_epoch_loss(f"epoch_loss_{i}.txt") 
