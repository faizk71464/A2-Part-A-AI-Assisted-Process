# main.py
"""Main script to run all visualizations."""

import numpy as np
import pandas as pd
import os
from config import OUTPUT_DIR

# Import all visualization functions
from question1_line_plot import create_line_plot, analyze_quadratic_trend
from question2_histogram import histogram_plot, analyze_distribution, detect_outliers, test_normality
from question3_bar_chart import bar_plot, rank_countries_by_population, check_data_quality
from question4_pie_chart import pie_plot, analyze_market_share

os.makedirs(OUTPUT_DIR, exist_ok=True)


def run_all_visualizations():
    """Run all visualizations from the portfolio."""
    print("=" * 60)
    print("🚀 RUNNING ALL VISUALIZATIONS")
    print("=" * 60)

    # Question 1 - Line Plot
    print("\n📈 QUESTION 1: Line Plot")
    print("-" * 40)
    create_line_plot()
    x = list(range(-10, 11))
    y = [value ** 2 for value in x]
    analyze_quadratic_trend(x, y)

    # Question 2 - Histogram
    print("\n📊 QUESTION 2: Histogram")
    print("-" * 40)
    np.random.seed(25)  # Original seed
    normal_data = np.random.normal(loc=50, scale=10, size=1000)
    histogram_plot(
        normal_data,
        bins=25,
        title="Histogram of Random Numbers",
        xlabel="Value",
        ylabel="Frequency",
        save_name="02_histogram.png"
    )
    analyze_distribution(normal_data)
    detect_outliers(normal_data)
    test_normality(normal_data)

    # Question 3 - Bar Chart
    print("\n📊 QUESTION 3: Bar Chart")
    print("-" * 40)
    population_df = pd.DataFrame({
        "country": ['Australia', 'India', 'Canada', 'Japan', 'Brazil'],
        "population_millions": [27, 1450, 41, 124, 216]
    })
    bar_plot(
        population_df["country"],
        population_df["population_millions"],
        title="Population of Different Countries",
        xlabel="Countries",
        ylabel="Population (Millions)",
        colors=['red', 'green', 'blue', 'orange', 'purple'],
        save_name="03_bar_chart.png"
    )
    rank_countries_by_population(population_df)
    check_data_quality(population_df)

    # Question 4 - Pie Chart
    print("\n📊 QUESTION 4: Pie Chart")
    print("-" * 40)
    market_share_df = pd.DataFrame({
        "brand": ['Samsung', 'Apple', 'Xiaomi', 'Oppo', 'Others'],
        "share_pct": [28, 27, 18, 12, 15]
    })
    pie_plot(
        market_share_df["brand"],
        market_share_df["share_pct"],
        title="Smartphone Market Share",
        colors=['gold', 'lightblue', 'lightgreen', 'tomato', 'violet'],
        save_name="04_pie_chart.png"
    )
    analyze_market_share(market_share_df)

    print("\n" + "=" * 60)
    print("✅ ALL VISUALIZATIONS COMPLETE")
    print("📁 All outputs saved to 'outputs/' directory")
    print("=" * 60)


if __name__ == "__main__":
    run_all_visualizations()