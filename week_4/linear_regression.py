
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import  mean_absolute_error, mean_squared_error, r2_score

data = {
    "Area": [1200, 1500, 1800, 2000, 2200, 2500, 2800, 3000, 3200, 3500],
    "Bedrooms": [2, 3, 3, 4, 4, 4, 5, 5, 5, 6],
    "Bathrooms": [1, 2, 2, 2, 3, 3, 3, 4, 4, 4],
    "Floors": [1, 1, 2, 2, 2, 2, 2, 2, 3, 3],
    "Age": [15, 10, 8, 5, 6, 4, 3, 2, 1, 1],
    "Price": [150000, 220000, 260000, 300000, 340000,
              380000, 420000, 470000, 500000, 550000]
}

df = pd.DataFrame(data)

X = df[["Area", "Bedrooms", "Bathrooms", "Floors", "Age"]]
y = df["Price"]


X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)


model = LinearRegression()

model.fit(X_train, y_train)

print("\nModel trained successfully!")


y_pred = model.predict(X_test)

comparison = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": y_pred
})

print("\nACTUAL VS PREDICTED")
print(comparison.round(2))



mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("\nMODEL EVALUATION")
print("----------------------")
print("MAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("RMSE:", round(rmse, 2))
print("R2 Score:", round(r2, 4))


plt.figure(figsize=(8, 6))

plt.scatter(
    y_test, y_pred,
    color="blue",
    label="Predictions"
)

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    "r--",
    label="Perfect Prediction"
)

plt.xlabel("Actual House Price")
plt.ylabel("Predicted House Price")
plt.title("Actual vs Predicted House Prices")

plt.legend()
plt.grid(True)
plt.show()


print("\nENTER HOUSE DETAILS TO PREDICT PRICE")

area = float(input("Enter area (sq. ft.): "))
bedrooms = int(input("Enter number of bedrooms: "))
bathrooms = int(input("Enter number of bathrooms: "))
floors = int(input("Enter number of floors: "))
age = float(input("Enter house age (years): "))

new_house = pd.DataFrame([{
    "Area": area,
    "Bedrooms": bedrooms,
    "Bathrooms": bathrooms,
    "Floors": floors,
    "Age": age
}])

predicted_price = model.predict(new_house)

print("\nPredicted House Price: $",predicted_price[0])