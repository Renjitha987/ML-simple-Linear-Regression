import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle

# Load dataset
dataset = pd.read_csv('fruits_dataset.csv')

# Select features and target
X = dataset.iloc[:, 1:2].values
y = dataset.iloc[:, 2:3].values

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0
)

# Train model
regressor = LinearRegression()
regressor.fit(X_train, y_train)

# Save trained model
pickle.dump(regressor, open("model.pkl", "wb"))

print("Model trained and saved successfully!")