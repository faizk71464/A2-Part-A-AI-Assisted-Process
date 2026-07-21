# comprehensive_analysis.py
"""Run all analyses and generate combined report."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
from scipy import stats
from config import OUTPUT_DIR

os.makedirs(OUTPUT_DIR, exist_ok=True)


def comprehensive_analysis():
    """Run all analyses and generate combined report."""

    # Generate data matching original
    np.random.seed(25)
    data = np.random.normal(loc=50, scale=10, size=1000)

    print("=" * 60)
    print("📊 COMPREHENSIVE DATA ANALYSIS REPORT")
    print("=" * 60)

    # 1. Basic Statistics
    print("\n1️⃣ DESCRIPTIVE STATISTICS")
    print("-" * 40)
    print(f"Sample Size: {len(data)}")
    print(f"Mean: {np.mean(data):.4f}")
    print(f"Median: {np.median(data):.4f}")
    print(f"Std Dev: {np.std(data):.4f}")
    print(f"Min: {np.min(data):.4f}")
    print(f"Max: {np.max(data):.4f}")

    # 2. Normality Tests
    print("\n2️⃣ NORMALITY TESTS")
    print("-" * 40)
    shapiro_stat, shapiro_p = stats.shapiro(data[:5000])
    print(f"Shapiro-Wilk p-value: {shapiro_p:.4f}")
    print(f"Normal Distribution: {'✅ Yes' if shapiro_p > 0.05 else '❌ No'}")

    # 3. Outlier Analysis
    print("\n3️⃣ OUTLIER ANALYSIS")
    print("-" * 40)
    Q1 = np.percentile(data, 25)
    Q3 = np.percentile(data, 75)
    IQR = Q3 - Q1
    outliers = data[(data < Q1 - 1.5*IQR) | (data > Q3 + 1.5*IQR)]
    print(f"Number of outliers: {len(outliers)}")
    print(f"Outlier percentage: {len(outliers)/len(data)*100:.2f}%")

    # 4. Visualization
    print("\n4️⃣ GENERATING VISUALIZATIONS")
    print("-" * 40)

    fig, axes = plt.subplots(2, 2, figsize=(12, 10))

    # Histogram
    axes[0, 0].hist(data, bins=25, color='skyblue', edgecolor='black')
    axes[0, 0].set_title('Histogram')
    axes[0, 0].set_xlabel('Value')
    axes[0, 0].set_ylabel('Frequency')

    # Box plot
    axes[0, 1].boxplot(data)
    axes[0, 1].set_title('Box Plot')
    axes[0, 1].set_ylabel('Value')

    # Q-Q plot
    stats.probplot(data, dist="norm", plot=axes[1, 0])
    axes[1, 0].set_title('Q-Q Plot')

    # Density plot
    axes[1, 1].hist(data, bins=25, density=True, alpha=0.6, color='skyblue')
    x = np.linspace(20, 80, 1000)
    axes[1, 1].plot(x, stats.norm.pdf(x, 50, 10), 'r-', lw=2)
    axes[1, 1].set_title('Density vs Normal')
    axes[1, 1].set_xlabel('Value')
    axes[1, 1].set_ylabel('Density')

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, 'comprehensive_analysis.png'), dpi=150)
    print("✅ Visualizations saved to 'outputs/comprehensive_analysis.png'")
    plt.show()

    print("\n" + "=" * 60)
    print("✅ ANALYSIS COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    comprehensive_analysis()