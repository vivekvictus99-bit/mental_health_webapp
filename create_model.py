import pickle
from sklearn.ensemble import RandomForestClassifier
import pandas as pd

# Dummy data for testing (columns must match your Flask form inputs)
data = pd.DataFrame({
    'sleep': [7, 4, 5, 6],
    'stress': [2, 7, 5, 3],
    'family': [0, 1, 0, 0],
    'support': [8, 3, 5, 7],
    'history': [0, 1, 0, 0],
    'target': [0, 2, 1, 0]  # 0=Healthy, 1=Stressed, 2=At Risk
})

X = data[['sleep','stress','family','support','history']]
y = data['target']

# Train Random Forest
model = RandomForestClassifier()
model.fit(X, y)

# Save model as model.pkl in your project folder
pickle.dump(model, open("C:\\Users\\Vivek\\OneDrive\\Desktop\\mental_health_project\\model.pkl", "wb"))

print("model.pkl created successfully!")
