import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (use raw string or forward slashes to avoid \B error)
df = pd.read_csv(r"C:\Agney MCA\agnyy project\BigWins_final.csv")

print("Dataset preview:")
print(df.head())

# Select only numeric columns for clustering
X = df[["Amount", "Number"]].values
print("\nNumeric data used for clustering:")
print(X[:5])

# Elbow method to find best k
wcss = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, init='k-means++', random_state=42)
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)

sns.set()
plt.plot(range(1, 11), wcss)
plt.title("The Elbow Method (Best k for lottery clusters)")
plt.xlabel("Number of clusters")
plt.ylabel("WCSS")
plt.show()

# Train final model
clusters = 5
kmeans = KMeans(n_clusters=clusters, init='k-means++', random_state=0)
y_kmeans = kmeans.fit_predict(X)

# Take user input for prediction
user_amount = int(input("\nEnter prize amount you are aiming for: "))
user_number = int(input("Enter your lottery number: "))
user_input = [[user_amount, user_number]]

pred_cluster = kmeans.predict(user_input)
print(f"\nYour numbers belong to cluster {pred_cluster[0]}")

# Suggest similar past winning numbers from that cluster
similar_numbers = df[y_kmeans == pred_cluster[0]][["Amount", "Number"]]
print("\nSimilar past winning numbers:")
print(similar_numbers.sample(5))

# Visualize clusters
plt.figure(figsize=(8, 8))
for i in range(clusters):
    plt.scatter(X[y_kmeans == i, 0], X[y_kmeans == i, 1], label=f'Cluster {i}')
plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1],
            s=200, c='red', marker='X', label='Centroids')
plt.title("Lottery Number Clusters")
plt.xlabel("Amount")
plt.ylabel("Number")
plt.legend()
plt.show()