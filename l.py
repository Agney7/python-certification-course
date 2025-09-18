import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data = pd.read_csv(r"C:\Agney MCA\agnyy project\Mall_Customers.csv")

print(data.isnull().sum())


print(data.info())
print(data.describe())


X = data[['Annual Income (k$)', 'Spending Score (1-100)']].values  


wcss = []
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, init='k-means++', n_init=10, random_state=42)
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)


plt.figure(figsize=(8,5))
plt.plot(range(1, 11), wcss, marker='o')
plt.title('Elbow Method For Optimal k')
plt.xlabel('Number of clusters')
plt.ylabel('WCSS')
plt.show()


kmeans = KMeans(n_clusters=5, init='k-means++', n_init=10, random_state=42)
y = kmeans.fit_predict(X)
print(y)

plt.figure(figsize=(8,8))
plt.scatter(X[y == 0, 0], X[y == 0, 1], s=50, c='blue', label='Cluster 1')
plt.scatter(X[y == 1, 0], X[y == 1, 1], s=50, c='green', label='Cluster 2')
plt.scatter(X[y == 2, 0], X[y == 2, 1], s=50, c='red', label='Cluster 3')
plt.scatter(X[y == 3, 0], X[y == 3, 1], s=50, c='cyan', label='Cluster 4')
plt.scatter(X[y == 4, 0], X[y == 4, 1], s=50, c='magenta', label='Cluster 5')


plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], s=200, c='yellow', label='Centroids')

plt.title('Clusters of Customers')
plt.xlabel('Annual Income (k$)')
plt.ylabel('Spending Score (1-100)')
plt.legend()
plt.show()
