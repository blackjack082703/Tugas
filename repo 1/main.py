import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

# =========================
# 1. Load dataset Iris
# =========================
dataset = load_iris()
features = dataset.data
labels = dataset.target

# =========================
# 2. Bagi data training & testing
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    features,
    labels,
    test_size=0.2,
    shuffle=True,
    random_state=42
)

# =========================
# 3. Inisialisasi & training model
# =========================
dt_model = DecisionTreeClassifier(
    criterion="gini",
    random_state=42
)
dt_model.fit(X_train, y_train)

# =========================
# 4. Prediksi data testing
# =========================
predictions = dt_model.predict(X_test)

# =========================
# 5. Evaluasi model
# =========================
accuracy = accuracy_score(y_test, predictions)
conf_matrix = confusion_matrix(y_test, predictions)

print("=== Hasil Klasifikasi Iris (Decision Tree) ===")
print(f"Akurasi Model : {accuracy:.2f}")
print("Confusion Matrix:")
print(conf_matrix)

# =========================
# 6. Visualisasi Decision Tree
# =========================
plt.figure(figsize=(12, 7))
plot_tree(
    dt_model,
    feature_names=dataset.feature_names,
    class_names=dataset.target_names,
    filled=True,
    rounded=True
)
plt.title("Decision Tree - Dataset Iris")
plt.show()
