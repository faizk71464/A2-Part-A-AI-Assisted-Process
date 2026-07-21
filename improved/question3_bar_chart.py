import pandas as pd
import matplotlib.pyplot as plt
import os

plt.style.use('seaborn-v0_8-whitegrid')

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def bar_plot(categories, values, title, xlabel, ylabel, colors=None, save_name=None):
    """
    Draw a labelled bar chart.
    """
    try:
        if len(categories) != len(values):
            raise ValueError("categories and values must be the same length")

        plt.figure(figsize=(8, 5))

        bars = plt.bar(categories,
                       values,
                       color=colors)

        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.grid(axis='y', alpha=0.3)

        for bar in bars:
            height = bar.get_height()

            plt.text(
                bar.get_x() + bar.get_width()/2,
                height,
                f'{int(height)}',
                ha='center',
                va='bottom'
            )

        if save_name:
            plt.savefig(os.path.join(OUTPUT_DIR, save_name),
                        dpi=150,
                        bbox_inches='tight')

        plt.show()

    except Exception as e:
        print(f"bar_plot failed: {e}")


# Question 3
population_df = pd.DataFrame({
    "country": ['USA', 'China', 'India', 'Russia', 'Brazil'],
    "population_millions": [331, 1439, 1380, 146, 213]
})

bar_plot(
    population_df["country"],
    population_df["population_millions"],
    title="Population of Five Countries (millions)",
    xlabel="Country",
    ylabel="Population (millions)",
    colors=['red', 'orange', 'green', 'blue', 'purple'],
    save_name="03_bar_chart.png"
)