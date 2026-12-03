import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_breast_cancer
data = load_breast_cancer()

df = pd.DataFrame(
    data.data,
    columns=data.feature_names
)

df['target'] = data.target

print(df.head())

plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x='mean radius',
    bins=25,
    kde=True
)

plt.title('Distribution of Mean Radius')
plt.xlabel('Mean Radius')
plt.ylabel('Frequency')

plt.show()

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x='target',
    y='mean radius'
)

plt.title('Mean Radius by Diagnosis')
plt.xlabel('Diagnosis (0 = Malignant, 1 = Benign)')
plt.ylabel('Mean Radius')

plt.show()


plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x='mean radius',
    y='mean perimeter',
    hue='target',
    palette='Set1'
)

plt.title('Mean Radius vs Mean Perimeter')
plt.show()

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x='target',
    hue='target',
    palette='Set2',
    legend=False
)

plt.title('Distribution of Diagnosis Classes')
plt.xlabel('Diagnosis (0 = Malignant, 1 = Benign)')
plt.ylabel('Number of Samples')

plt.show()

plt.figure(figsize=(16, 12))

correlation = df.corr()

sns.heatmap(
    correlation,
    cmap='coolwarm',
    annot=False,
    linewidths=0.2
)

plt.title('Feature Correlation Heatmap')
plt.show()


df[['mean radius', 'mean texture',
    'mean perimeter', 'mean area']].hist(
    figsize=(12, 8),
    bins=20
)

plt.tight_layout()
plt.show()