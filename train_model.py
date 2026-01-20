import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Sample training data
data = {
    'unit1': [40, 20, 35, 50, 15],
    'unit2': [42, 25, 30, 55, 20],
    'unit3': [45, 28, 33, 60, 18],
    'unit4': [48, 22, 36, 58, 25],
    'unit5': [46, 21, 32, 54, 19],
    'final_score': [75, 45, 60, 85, 35]
}

df = pd.DataFrame(data)
X = df[['unit1', 'unit2', 'unit3', 'unit4', 'unit5']]
y = df['final_score']

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, 'student_performance_model.pkl')
print("✅ AI Model trained and saved successfully!")
