from itertools import combinations
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

cols = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
column_names = cols + ['species']

names_dict = {
    'sepal_length': 'długość działki kielicha',
    'sepal_width': 'szerokość działki kielicha',
    'petal_length': 'długość płatka',
    'petal_width': 'szerokość płatka',
}

df_train = pd.read_csv('data3_train.csv', names=column_names)
df_test = pd.read_csv('data3_test.csv', names=column_names)

y_train = df_train['species']
y_test = df_test['species']
labels = y_train.unique()

scaler = StandardScaler()
x_train_scaled = pd.DataFrame(scaler.fit_transform(df_train[cols]), columns=cols)
x_test_scaled = pd.DataFrame(scaler.transform(df_test[cols]), columns=cols)

pairs = combinations(cols, 2)
feature_sets = [cols] + [list(pair) for pair in pairs]
k_values = list(range(1, 16))

for features in feature_sets:
    accuracies = []
    predictions_by_k = {}

    for k in k_values:
        knn = KNeighborsClassifier(n_neighbors=k, weights='distance')
        knn.fit(x_train_scaled[features], y_train)
        predictions = knn.predict(x_test_scaled[features])

        predictions_by_k[k] = predictions
        accuracies.append(accuracy_score(y_test, predictions) * 100)

    best_acc = max(accuracies)
    best_k = k_values[accuracies.index(best_acc)]
    best_preds = predictions_by_k[best_k]

    if len(features) == 4:
        title = 'Wszystkie 4 cechy'
    else:
        title = f"{names_dict[features[0]]} vs {names_dict[features[1]]}"

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    fig.suptitle(title, fontsize=12)

    ax1.plot(k_values, accuracies, marker='o')
    ax1.scatter(best_k, best_acc, color='red', s=80, zorder=2,
                label=f'Wybrane k={best_k} ({best_acc:.2f}%)')
    ax1.set_title('Skuteczność klasyfikacji dla k = 1..15')
    ax1.set_xlabel('k')
    ax1.set_ylabel('Poprawnie sklasyfikowane [%]')
    ax1.set_xticks(k_values)
    ax1.set_ylim(max(0, min(accuracies) - 5), 102)
    ax1.grid(True)
    ax1.legend()

    cm = confusion_matrix(y_test, best_preds, labels=labels)
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=labels)
    disp.plot(ax=ax2, cmap='Greys', colorbar=False)
    ax2.set_title(f'Macierz pomyłek (k = {best_k})')
    ax2.set_xlabel('Przewidziany gatunek')
    ax2.set_ylabel('Rzeczywisty gatunek')

    plt.tight_layout()
    plt.show()
