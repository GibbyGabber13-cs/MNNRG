import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
def plot_final_loss():
    script_dir = Path(__file__).parent.resolve()
    epochlossFile = script_dir / Path("FEC.txt")
    noiseFile = script_dir / Path("noise.txt")
    if not epochlossFile.exists():
        print(f"ERROR: {epochlossFile} does not exist")
        return
    if not noiseFile.exists():
        print(f"ERROR: {noiseFile} does not exist")
        return
    epochloss = np.loadtxt(epochlossFile)
    noise = np.loadtxt(noiseFile)
    N = np.arange(1, len(epochloss) + 1)
    plt.figure()
    plt.plot(epochloss, marker="o")
    plt.plot(noise, marker="o")
    plt.xlabel("Epoch Iteration")
    plt.ylabel("Final Loss")
    plt.title("final N acuracy")
    plt.xticks(N)
    plt.show()
    plt.savefig(training_results / epochlossFile.with_suffix(".png").name, dpi=300)
    plt.close()
if __name__ == "__main__":
    plot_final_loss()
