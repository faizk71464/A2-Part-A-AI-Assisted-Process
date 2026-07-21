# question4_pie_chart.py
# Question 4 - Pie Chart

import pandas as pd
import matplotlib.pyplot as plt
import os
from validators import validate_positive_sum
from config import OUTPUT_DIR, PLOT_STYLE, FIGURE_DPI

plt.style.use(PLOT_STYLE)
os.makedirs(OUTPUT_DIR, exist_ok=True)


def pie_plot(labels, values, title, colors=None, save_name=None):
    """Draw a pie chart with percentage labels."""
    try:
        validate_positive_sum(values, "values")

        plt.figure(figsize=(8, 6))

        plt.pie(
            values,
            labels=labels,
            colors=colors,
            autopct='%1.1f%%',
            startangle=140,
            shadow=True
        )

        plt.title(title)
        plt.axis('equal')

        # Add legend
        plt.legend(
            labels,
            title="Manufacturers",
            loc="upper right"
        )

        if save_name:
            plt.savefig(os.path.join(OUTPUT_DIR, save_name),
                        dpi=FIGURE_DPI,
                        bbox_inches='tight')
            print(f"✅ Pie chart saved to {OUTPUT_DIR}/{save_name}")

        plt.show()

    except Exception as e:
        print(f"pie_plot failed: {e}")


def analyze_market_share(df):
    """Analyze market share distribution."""
    print("\n📊 Market Share Analysis:")
    print("-" * 40)

    total = df['share_pct'].sum()
    print(f"Total Market Share: {total}%")

    # Find dominant players
    dominant = df[df['share_pct'] > 15]
    if len(dominant) > 0:
        print(f"\n🏢 Dominant Players (>15% market share):")
        for _, row in dominant.iterrows():
            print(f"   {row['brand']}: {row['share_pct']}%")

    # Check if sum is 100%
    if abs(total - 100) < 0.01:
        print(f"\n✅ Market shares sum to 100%")
    else:
        print(f"\n⚠️ Market shares sum to {total}% (should be 100%)")


if __name__ == "__main__":
    # ORIGINAL DATA from portfolio3_original.ipynb
    market_share_df = pd.DataFrame({
        "brand": ['Samsung', 'Apple', 'Xiaomi', 'Oppo', 'Others'],
        "share_pct": [28, 27, 18, 12, 15]
    })

    print("\n📊 Original Data from Portfolio:")
    print(market_share_df)

    # Create pie chart
    pie_plot(
        market_share_df["brand"],
        market_share_df["share_pct"],
        title="Smartphone Market Share",
        colors=['gold', 'lightblue', 'lightgreen', 'tomato', 'violet'],
        save_name="04_pie_chart.png"
    )

    # Run analysis
    analyze_market_share(market_share_df)