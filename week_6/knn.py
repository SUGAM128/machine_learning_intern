import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report

data = load_breast_cancer()

X = pd.DataFrame(data.data, columns=data.feature_names)
y = data.target

print("Dataset Shape:", X.shape)
print("\nFirst Five Rows:")
print(X.head())

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

k_values = [1, 3, 5, 7, 9, 11, 13, 15]

results = []

for k in k_values:

    model = KNeighborsClassifier(n_neighbors=k)

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)

    results.append({
        "K": k,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1
    })

results_df = pd.DataFrame(results)

print("\nKNN Performance for Different K Values:")
print(results_df.round(4).to_string(index=False))

best_k = results_df.loc[results_df["Accuracy"].idxmax(), "K"]

print("\nBest K Value:", best_k)

best_model = KNeighborsClassifier(n_neighbors=int(best_k))
best_model.fit(X_train, y_train)

y_pred = best_model.predict(X_test)

print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=data.target_names))

results_df.set_index("K").plot(
    kind="line", marker="o", figsize=(9, 5)
)

plt.title("KNN Performance for Different K Values")
plt.xlabel("Number of Neighbors (K)")
plt.ylabel("Score")
plt.xticks(k_values)
plt.grid()
plt.show()