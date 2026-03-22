import matplotlib.pyplot as plt

def create_bar_chart(data, title="Results"):
    plt.bar(data.keys(), data.values())
    plt.title(title)
    plt.savefig("chart.png")
