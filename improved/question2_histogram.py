# question2_histogram.py
# Question 2 - Histogram

import numpy as np
import matplotlib.pyplot as plt
import os
from scipy import stats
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
        "Skewness": stats.skew(data),
        "Kurtosis": stats.kurtosis(data),
        "25th Percentile": np.percentile(data, 25),
        "75th Percentile": np.percentile(data, 75)
    }

    for key, value in stats_dict.items():
        print(f"{key:15} : {value:.4f}")
    
    return stats_dict


def detect_outliers(data, method='iqr'):
    """Detect outliers using IQR or Z-score method."""
    if method == 'iqr':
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

    elif method == 'zscore':
        z_scores = np.abs(stats.zscore(data))
        threshold = 3
        outliers = data[z_scores > threshold]
        print(f"\n🔍 Outlier Detection (Z-Score Method):")
        print(f"   Threshold: {threshold}")
        print(f"   Number of outliers: {len(outliers)}")
        return outliers


def test_normality(data):
    """Test if data follows normal distribution."""
    # Shapiro-Wilk test
    shapiro_stat, shapiro_p = stats.shapiro(data[:5000])  # Shapiro has limit of 5000

    # Kolmogorov-Smirnov test (compare to normal)
    ks_stat, ks_p = stats.kstest(data, 'norm')

    print("\n📈 Normality Tests:")
    print("-" * 40)
    print(f"Shapiro-Wilk Test:")
    print(f"   Statistic: {shapiro_stat:.4f}")
    print(f"   P-value: {shapiro_p:.4f}")
    print(f"   Normal: {'✅ Yes' if shapiro_p > 0.05 else '❌ No'}")
    print(f"\nKolmogorov-Smirnov Test:")
    print(f"   Statistic: {ks_stat:.4f}")
    print(f"   P-value: {ks_p:.4f}")
    print(f"   Normal: {'✅ Yes' if ks_p > 0.05 else '❌ No'}")


if __name__ == "__main__":
    # Generate data
    np.random.seed(42)
    normal_data = np.random.normal(0, 1, 1000)

    # Create histogram
    histogram_plot(
        normal_data,
        bins=30,
        title="Histogram of 1000 Random Numbers (Normal Distribution)",
        xlabel="Value",
        ylabel="Frequency",
        save_name="02_histogram.png"
    )

    # Run analyses
    stats_dict = analyze_distribution(normal_data)
    detect_outliers(normal_data, method='iqr')
    test_normality(normal_data)