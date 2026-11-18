import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
from itertools import combinations


column_names = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
df = pd.read_csv('data2.csv', names=column_names)

names_dict = {
    'sepal_length': 'długość działki kielicha',
    'sepal_width': 'szerokość działki kielicha',
    'petal_length': 'długość płatka',
    'petal_width': 'szerokość płatka',
}

scaler = StandardScaler()
scaled_df = scaler.fit_transform(df)

# Grupowanie dla k = 3
kmeans = KMeans(n_clusters=3, random_state=0)
kmeans.fit(scaled_df)

pairs = list(combinations(column_names, 2))
clusters = kmeans.labels_

centroids_scaled = kmeans.cluster_centers_
centroids_original = scaler.inverse_transform(centroids_scaled)
centroids_df = pd.DataFrame(centroids_original, columns=column_names)

fig, axes = plt.subplots(3, 2, figsize=(10, 15))


for (feat1, feat2), ax in zip(pairs, axes.ravel()):
    ax.scatter(df[feat1], df[feat2], c=clusters)
    ax.scatter(centroids_df[feat1], centroids_df[feat2], c='red', marker='D', edgecolors='black')

    ax.set_xlabel(f'{names_dict[feat1]} [cm]')
    ax.set_ylabel(f'{names_dict[feat2]} [cm]')
    ax.set_title(f"Podział na grupy dla\n {names_dict[feat1]} vs {names_dict[feat2]}")

plt.tight_layout()
plt.savefig('wykres_3k')

wcss_values = []
print("Wyniki dla k od 2 do 10:")

for k in range(2, 11):
    model = KMeans(n_clusters=k, random_state=0)
    model.fit(scaled_df)

    iterations = model.n_iter_
    wcss = model.inertia_
    wcss_values.append(wcss)

    print(f"k = {k}, Liczba iteracji: {iterations}, WCSS: {wcss:.4f}")

plt.figure()
plt.title("Wartości WCSS w zależości od liczby klastrów")
plt.plot(range(2, 11), wcss_values)
plt.grid(True)
plt.xlabel('Liczba klastrów k')
plt.ylabel('WCSS')
plt.savefig('wykres_wcss')
