import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report

iris = load_iris()

X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

depth_values = [1, 2, 3, 4, 5, None]

for depth in depth_values:

    model = DecisionTreeClassifier(max_depth=depth, random_state=42)

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    print("\nTree Depth:", depth)
    print("Training Accuracy:", accuracy_score(y_train, model.predict(X_train)))
    print("Testing Accuracy:", accuracy_score(y_test, y_pred))

model = DecisionTreeClassifier(max_depth=3, random_state=42)

model.fit(X_train, y_train)

plt.figure(figsize=(16, 9))

plot_tree(
    model,
    feature_names=iris.feature_names,
    class_names=iris.target_names,
    filled=True,
    rounded=True
)

plt.title("Decision Tree Visualization")
plt.show()

y_pred = model.predict(X_test)

print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=iris.target_names))