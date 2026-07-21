# question2_histogram.py
# Question 2 - Histogram

import numpy as np
import matplotlib.pyplot as plt
import os
from config import OUTPUT_DIR, PLOT_STYLE, FIGURE_DPI

plt.style.use(PLOT_STYLE)
os.makedirs(OUTPUT_DIR, exist_ok=True)


def histogram_plot(data, bins, title, xlabel, ylabel, save_name=None):
    """Draw a histogram."""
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
                        dpi=FIGURE_DPI,
                        bbox_inches='tight')
            print(f"✅ Histogram saved to {OUTPUT_DIR}/{save_name}")

        plt.show()

    except Exception as e:
        print(f"histogram_plot failed: {e}")


def analyze_distribution(data):
    """Calculate and display descriptive statistics."""
    print("\n📊 Descriptive Statistics:")
    print("-" * 40)
    
    stats_dict = {
        "Mean": np.mean(data),
        "Median": np.median(data),
        "Std Dev": np.std(data),
        "Min": np.min(data),
        "Max": np.max(data),
        "25th Percentile": np.percentile(data, 25),
        "75th Percentile": np.percentile(data, 75)
    }

    for key, value in stats_dict.items():
        print(f"{key:15} : {value:.4f}")
    
    return stats_dict


def detect_outliers(data):
    """Detect outliers using IQR method."""
    Q1 = np.percentile(data, 25)
    Q3 = np.percentile(data, 75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    outliers = [x for x in data if x < lower_bound or x > upper_bound]

    print(f"\n🔍 Outlier Detection (IQR Method):")
    print(f"   Lower bound: {lower_bound:.4f}")
    print(f"   Upper bound: {upper_bound:.4f}")
    print(f"   Number of outliers: {len(outliers)}")
    print(f"   Outlier percentage: {len(outliers)/len(data)*100:.2f}%")
    return outliers


def test_normality(data):
    """Test if data follows normal distribution."""
    try:
        from scipy import stats
        # Shapiro-Wilk test
        shapiro_stat, shapiro_p = stats.shapiro(data[:5000])
        
        print("\n📈 Normality Tests:")
        print("-" * 40)
        print(f"Shapiro-Wilk Test:")
        print(f"   Statistic: {shapiro_stat:.4f}")
        print(f"   P-value: {shapiro_p:.4f}")
        print(f"   Normal: {'✅ Yes' if shapiro_p > 0.05 else '❌ No'}")
    except:
        print("\n📈 Normality Tests: scipy not available")


if __name__ == "__main__":
    # Generate data (matching original)
    np.random.seed(25)  # Original seed from notebook
    normal_data = np.random.normal(loc=50, scale=10, size=1000)

    # Create histogram
    histogram_plot(
        normal_data,
        bins=25,  # Original bins from notebook
        title="Histogram of Random Numbers",
        xlabel="Value",
        ylabel="Frequency",
        save_name="02_histogram.png"
    )

    # Run analyses
    analyze_distribution(normal_data)
    detect_outliers(normal_data)
    test_normality(normal_data)