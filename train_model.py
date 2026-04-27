import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Load data
df = pd.read_csv('data/carbon_data.csv')

# Rename columns
df = df.rename(columns={
    'Datetime (UTC)': 'datetime',
    'Carbon intensity gCO₂eq/kWh (direct)': 'carbon_intensity'
})

# Keep only needed columns
df = df[['datetime', 'carbon_intensity']]

# Convert datetime
df['datetime'] = pd.to_datetime(df['datetime'])
df['hour'] = df['datetime'].dt.hour

# Features & target
X = df[['hour']]
y = df['carbon_intensity']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
with open('model/model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Model trained and saved!")