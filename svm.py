import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, GridSearchCV, RandomizedSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report
from presvm import preprocess_data
from sklearn.metrics.pairwise import euclidean_distances
from scipy.stats import uniform

# preprocess
dataset = 'games_final_reduction.csv'
X_train, X_test, y_train, y_test, scaler, df, train_idx, test_idx = preprocess_data(dataset)

# loads from the games_final_reduction.csv, splits into training and test
# scales the data, then retures a dataframe

# SVM model
svm = SVC()

# defines for the hyperparameter tuning
param_grid = {
    'C': [0.01, 0.1, 1, 10],
    'kernel': ['linear', 'rbf'],
    'gamma': ['scale', 'auto'],
}

# performing grid search to find best hyperparam
grid_search = GridSearchCV(svm, param_grid, cv=5, scoring='accuracy', verbose=1)
grid_search.fit(X_train, y_train)

# fit it to the training data
best_svm = grid_search.best_estimator_
y_pred_best = best_svm.predict(X_test)

accuracy = accuracy_score(y_test, y_pred_best)
print(f"Test accuracy: {accuracy:.4f}")

report = classification_report(y_test, y_pred_best, target_names=['Bad', 'Good'])

param_dist = {
    'C': uniform(0.01, 10),
    'kernel': ['linear', 'rbf'],
    'gamma': ['scale', 'auto'],
}

# randomized param search then fit the model
random_search = RandomizedSearchCV(svm, param_distributions=param_dist, n_iter=50, cv=5, scoring='accuracy', verbose=1, random_state=42)
random_search.fit(X_train, y_train)

best_svm_random = random_search.best_estimator_
y_pred_random_best = best_svm_random.predict(X_test)

accuracy_random = accuracy_score(y_test, y_pred_random_best)
report_random = classification_report(y_test, y_pred_random_best, target_names=['Bad', 'Good'])

# quality prediction for new game
new_game = np.array([[80, 0.85, 500, 30, 10, 15]])
new_game_scaled = scaler.transform(new_game)

prediction = best_svm.predict(new_game_scaled)
if prediction == 1:
    print("This game is predicted to be Good (Rating >= 75)")
else:
    print("This game is predicted to be Bad (Rating < 75)")

# find the closest games
distances = euclidean_distances(new_game_scaled, X_train).flatten()
closest_game_idx = train_idx[np.argmin(distances)]

closest_game = df.loc[closest_game_idx]
print("\nClosest game in the dataset:")
print(closest_game[['Game Title', 'Average Rating', '# of user reviews', 'Time to finish main story']])

# correlation heatmap
# plt.figure(figsize=(10, 8))
# corr_matrix = df[['Average Rating', 'Ratio of positive reviews', '# of user reviews',
#                   'Current price', 'Time to finish main story', 'Time to finish with extras']].corr()
# sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="coolwarm")
# plt.title('Correlation Heatmap')
# plt.show()

# analyze closest games
distances = euclidean_distances(new_game_scaled, X_train).flatten()

training_data_with_distances = pd.DataFrame({
    'Distance': distances,
    'Label': y_train,
    'Game Title': df.loc[train_idx]['Game Title'].values,
    'Average Rating': df.loc[train_idx]['Average Rating'].values,
})

sorted_games = training_data_with_distances.sort_values(by='Distance')

print("\nClosest games in the dataset:")
print(sorted_games.head(10)[['Game Title', 'Average Rating', 'Distance', 'Label']])

closest_good_games = sorted_games[sorted_games['Label'] == 1].head(5)
closest_bad_games = sorted_games[sorted_games['Label'] == 0].head(5)

print("\nClosest Good games:")
print(closest_good_games[['Game Title', 'Average Rating', 'Distance']])

print("\nClosest Bad games:")
print(closest_bad_games[['Game Title', 'Average Rating', 'Distance']])

# bar plot for good visualization
top_n = 10
closest_games = sorted_games.head(top_n)

plt.figure(figsize=(12, 8))
plt.barh(closest_games['Game Title'], closest_games['Distance'], color='skyblue', edgecolor='k')
plt.gca().invert_yaxis()
plt.title('Distances of Closest Games', fontsize=16)
plt.xlabel('Distance', fontsize=14)
plt.ylabel('Game Title', fontsize=14)
plt.show()
