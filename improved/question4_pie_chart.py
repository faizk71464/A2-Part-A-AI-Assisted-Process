import pandas as pd
import matplotlib.pyplot as plt
import os

plt.style.use('seaborn-v0_8-whitegrid')

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def pie_plot(labels, values, title, colors=None, save_name=None):
    """
    Draw a pie chart with percentage labels.
    """
    try:
        if round(sum(values), 2) <= 0:
            raise ValueError("values must sum to a positive number")

        plt.figure(figsize=(8, 6))

        plt.pie(
            values,
            labels=labels,
            colors=colors,
            autopct='%1.1f%%',
            startangle=90,
            shadow=True
        )

        plt.title(title)
        plt.axis('equal')

        if save_name:
            plt.savefig(os.path.join(OUTPUT_DIR, save_name),
                        dpi=150,
                        bbox_inches='tight')

        plt.show()

    except Exception as e:
        print(f"pie_plot failed: {e}")


# Question 4
market_share_df = pd.DataFrame({
    "brand": ['Apple', 'Samsung', 'Xiaomi', 'Oppo', 'Others'],
    "share_pct": [28, 22, 12, 10, 28]
})

pie_plot(
    market_share_df["brand"],
    market_share_df["share_pct"],
    title="Smartphone Market Share",
    colors=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99', '#c2c2f0'],
    save_name="04_pie_chart.png"
)