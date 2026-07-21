# question3_bar_chart.py
# Question 3 - Bar Chart

import pandas as pd
import matplotlib.pyplot as plt
import os
from validators import validate_length_equal
from config import OUTPUT_DIR, PLOT_STYLE, FIGURE_DPI

plt.style.use(PLOT_STYLE)
os.makedirs(OUTPUT_DIR, exist_ok=True)


def bar_plot(categories, values, title, xlabel, ylabel, colors=None, save_name=None):
    """Draw a labelled bar chart."""
    try:
        validate_length_equal(categories, values, "categories", "values")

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
                height + 10,
                f'{int(height)}',
                ha='center',
                va='bottom'
            )

        if save_name:
            plt.savefig(os.path.join(OUTPUT_DIR, save_name),
                        dpi=FIGURE_DPI,
                        bbox_inches='tight')
            print(f"✅ Bar chart saved to {OUTPUT_DIR}/{save_name}")

        plt.show()

    except Exception as e:
        print(f"bar_plot failed: {e}")


def rank_countries_by_population(df):
    """Rank countries by population and show insights."""
    sorted_df = df.sort_values('population_millions', ascending=False)

    print("\n🏆 Population Rankings:")
    print("-" * 40)
    for idx, row in enumerate(sorted_df.itertuples(), 1):
        print(f"{idx}. {row.country}: {row.population_millions:,} million")

    total = df['population_millions'].sum()
    print(f"\n📊 Total Population: {total:,} million")


def check_data_quality(df):
    """Comprehensive data quality assessment."""
    print("\n🔍 Data Quality Report:")
    print("-" * 50)

    # Missing values
    missing = df.isnull().sum()
    if missing.sum() > 0:
        print(f"⚠️ Missing values found: {missing.sum()}")
    else:
        print("✅ No missing values")

    # Duplicates
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        print(f"⚠️ Duplicate rows found: {duplicates}")
    else:
        print("✅ No duplicate rows")


if __name__ == "__main__":
    # ORIGINAL DATA from portfolio3_original.ipynb
    population_df = pd.DataFrame({
        "country": ['Australia', 'India', 'Canada', 'Japan', 'Brazil'],
        "population_millions": [27, 1450, 41, 124, 216]
    })

    print("\n📊 Original Data from Portfolio:")
    print(population_df)

    # Create bar chart
    bar_plot(
        population_df["country"],
        population_df["population_millions"],
        title="Population of Different Countries",
        xlabel="Countries",
        ylabel="Population (Millions)",
        colors=['red', 'green', 'blue', 'orange', 'purple'],
        save_name="03_bar_chart.png"
    )

    # Run analyses
    rank_countries_by_population(population_df)
    check_data_quality(population_df)