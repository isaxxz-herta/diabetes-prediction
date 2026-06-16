import matplotlib.pyplot as plt
import seaborn as sns
import os

def save_bar_chart(results, metric, path):
    models = list(results.keys())
    values = [results[m][metric] for m in models]

    plt.figure()
    sns.barplot(x=models, y=values)
    plt.title(metric)

    plt.savefig(path)
    plt.close()

def save_confusion_heatmap(cm, path):
    plt.figure()
    sns.heatmap(cm, annot=True, fmt="d")
    plt.savefig(path)
    plt.close()