#Question 1 - Line Plot ( y=x^2 )

import matplotlib.pyplot as plt


def create_line_plot():
    """Create a line plot for y = x² from -10 to 10."""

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
    plt.show()


if __name__ == "__main__":
    create_line_plot()
    