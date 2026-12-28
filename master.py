import Data_Sets.Data_set_Builder as Data_set_Builder
import Data_Sets.Data_Encoder as Data_Encoder
import finalError
import addi
import epochPlot
max = 10
for i in range(max):
    i += 1
    print(f"generating data set {i} of {max}")
    Data_set_Builder.main(0, i)
    Data_Encoder.main()
    addi.main(5000, 8, 1e-3, i)
    epochPlot.plot_epoch_loss(f"epoch_loss_{i}.txt")
finalError.plot_final_loss()
