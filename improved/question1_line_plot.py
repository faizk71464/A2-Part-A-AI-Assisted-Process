# question1_line_plot.py
# Question 1 - Line Plot (y=x²)

import matplotlib.pyplot as plt
import os
import numpy as np
from config import OUTPUT_DIR, PLOT_STYLE, FIGURE_DPI

plt.style.use(PLOT_STYLE)
os.makedirs(OUTPUT_DIR, exist_ok=True)


def create_line_plot(save_name="01_line_plot.png"):
    """Create a line plot for y = x² from -10 to 10."""
    try:
        x = list(range(-10, 11))
        y = [value ** 2 for value in x]

        plt.figure(figsize=(8, 5))

        plt.plot(
            x,
            y,
            color="darkgreen",
            linewidth=2,
            marker="o",
            label=r"$y=x^2$"
        )

        plt.title("Line Plot of y = x²")
        plt.xlabel("X Values")
        plt.ylabel("Y Values")

        plt.grid(True, linestyle="--", alpha=0.7)
        plt.legend()

        plt.tight_layout()
        plt.savefig(os.path.join(OUTPUT_DIR, save_name), dpi=FIGURE_DPI)
        plt.show()
        print(f"✅ Line plot saved to {OUTPUT_DIR}/{save_name}")

    except Exception as e:
        print(f"create_line_plot failed: {e}")


def analyze_quadratic_trend(x, y):
    """Analyze the quadratic trend of y = x²."""
    print("\n📐 Quadratic Analysis:")
    print("-" * 40)

    # Calculate rate of change
    dy = np.diff(y)
    dx = np.diff(x)
    slope = dy / dx

    print(f"Symmetry: x² is symmetric about x=0")
    print(f"Minimum value: y = 0 at x = 0")
    print(f"Rate of change:")
    print(f"   From x=-10 to 0: Decreasing (slope negative)")
    print(f"   From x=0 to 10: Increasing (slope positive)")

    # Calculate area under curve (approximate) - FIXED
    # Using np.trapezoid instead of np.trapz (newer NumPy)
    try:
        # Try new function name first
        area = np.trapezoid(y, x)
    except AttributeError:
        # Fallback to old function name
        area = np.trapz(y, x)
    
    print(f"\nApproximate area under curve: {area:.2f} square units")
    
    # Additional analysis
    print(f"\n📊 Additional Statistics:")
    print(f"   Maximum y value: {max(y)}")
    print(f"   Minimum y value: {min(y)}")
    print(f"   Range of y values: {max(y) - min(y)}")


if __name__ == "__main__":
    create_line_plot()
    
    # Additional analysis
    x = list(range(-10, 11))
    y = [value ** 2 for value in x]
    analyze_quadratic_trend(x, y)