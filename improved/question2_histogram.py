import numpy as np
import matplotlib.pyplot as plt
import os

plt.style.use('seaborn-v0_8-whitegrid')

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def histogram_plot(data, bins, title, xlabel, ylabel, save_name=None):
    """
    Draw a histogram.
    """
    try:
        if len(data) == 0:
            raise ValueError("data cannot be empty")

        plt.figure(figsize=(8, 5))
        plt.hist(data,
                 bins=bins,
                 color='skyblue',
                 edgecolor='black')

        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.grid(True, alpha=0.3)

        if save_name:
            plt.savefig(os.path.join(OUTPUT_DIR, save_name),
                        dpi=150,
                        bbox_inches='tight')

        plt.show()

    except Exception as e:
        print(f"histogram_plot failed: {e}")


# Question 2
np.random.seed(42)
normal_data = np.random.normal(0, 1, 1000)

histogram_plot(
    normal_data,
    bins=30,
    title="Histogram of 1000 Random Numbers (Normal Distribution)",
    xlabel="Value",
    ylabel="Frequency",
    save_name="02_histogram.png"
)