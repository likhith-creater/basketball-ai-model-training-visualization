import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# --------------------------------
# STEP 1: Create Basketball Dataset
# --------------------------------

# Shooting distances in meters
X = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1)

# Shooting results
# 1 = Scored, 0 = Missed
y = np.array([1, 1, 1, 1, 0, 0, 0, 0])


# --------------------------------
# STEP 2: Create AI Model
# --------------------------------

model = LogisticRegression()


# --------------------------------
# STEP 3: Train the Model
# --------------------------------

model.fit(X, y)

print("Basketball AI Training Completed!")


# --------------------------------
# STEP 4: Make Predictions
# --------------------------------

predictions = model.predict(X)

accuracy = accuracy_score(y, predictions)

print("Model Accuracy:", accuracy * 100, "%")


# --------------------------------
# STEP 5: Predict New Shooting Distance
# --------------------------------

new_distance = np.array([[3.5]])

result = model.predict(new_distance)

probability = model.predict_proba(new_distance)

print("\nNew Shooting Distance:", new_distance[0][0], "meters")

print("Scoring Probability:",
      round(probability[0][1] * 100, 2), "%")

if result[0] == 1:
    print("Prediction: Likely to Score")
else:
    print("Prediction: Likely to Miss")


# --------------------------------
# STEP 6: Visualize Training Results
# --------------------------------

distances = np.linspace(1, 8, 100).reshape(-1, 1)

probabilities = model.predict_proba(distances)[:, 1]

plt.figure(figsize=(10, 6))

# Actual shooting results
plt.scatter(X, y, label="Actual Results")

# AI prediction curve
plt.plot(
    distances,
    probabilities,
    label="AI Prediction"
)

plt.xlabel("Shooting Distance (meters)")

plt.ylabel("Scoring Probability")

plt.title("Basketball AI - Model Training Visualization")

plt.legend()

plt.grid()

plt.show()