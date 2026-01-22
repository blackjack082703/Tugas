import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# ==============================
# 1. Dataset
# ==============================
data = {
    "Annual_Income": [15, 16, 17, 18, 19, 55, 57, 58, 60, 65],
    "Spending_Score": [39, 81, 6, 77, 40, 76, 94, 50, 60, 70]
}

df = pd.DataFrame(data)

# ==============================
# 2. Feature Scaling
# ==============================
scaler = StandardScaler()
scaled_data = scaler.fit_transform(df)

# ==============================
# 3. K-Means Clustering
# ==============================
kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

df["Cluster"] = kmeans.fit_predict(scaled_data)

# ==============================
# 4. Output Result
# ==============================
print("\n=== HASIL CLUSTERING CUSTOMER (K-MEANS) ===")
print(df)

# ==============================
# 5. Visualization
# ==============================
plt.figure(figsize=(8, 6))
plt.scatter(
    df["Annual_Income"],
    df["Spending_Score"],
    c=df["Cluster"],
    cmap="viridis",
    s=100
)

# Plot centroid (dikembalikan ke skala asli)
centroids = scaler.inverse_transform(kmeans.cluster_centers_)
plt.scatter(
    centroids[:, 0],
    centroids[:, 1],
    c="red",
    s=200,
    marker="X",
    label="Centroid"
)

plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation using K-Means")
plt.legend()
plt.grid(True)
plt.show()
