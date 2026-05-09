from sklearn.linear_model import LogisticRegression
import pickle

# Dummy Training Data
X = [
    [22, 30000, 40, 600, 10000],
    [45, 80000, 80, 750, 20000],
    [30, 50000, 60, 700, 15000]
]

y = [0, 1, 1]

model = LogisticRegression()

model.fit(X, y)

# Save Model
pickle.dump(model, open("model.pkl", "wb"))

print("Model Saved Successfully")