import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import pickle

# Load dataset
data = pd.read_csv("health_dataset.csv",on_bad_lines='skip')

# Features
features = ['Age', 'Blood_Pressure', 'Heart_Rate']
X = data[features]

# Standardize data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# Save PCA model and scaler
pickle.dump(pca, open("pca_model.pkl", "wb"))
pickle.dump(scaler, open("scaler.pkl", "wb"))

print("PCA training complete and models saved.")
