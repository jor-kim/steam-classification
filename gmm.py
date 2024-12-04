import numpy as np
from sklearn.mixture import GaussianMixture
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import seaborn as sns
import pandas as pd
from sklearn import preprocessing
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import OrdinalEncoder


dataset = "tags_encoded.csv"
df = pd.read_csv(dataset)

GameID = df['app_id']
GameTitle = df['title']

df['date_release'] = pd.to_datetime(df['date_release'])
df['Year'] = df['date_release'].dt.year
df['Month'] = df['date_release'].dt.month
df['Day'] = df['date_release'].dt.day

list_rating = df['rating'].to_list()
arr_rating = np.array(list_rating).reshape(-1, 1)

ordinal_encoder = OrdinalEncoder(categories=[['Overwhelmingly Negative', 'Very Negative', 'Negative', 'Mostly Negative', 'Mixed', 'Mostly Positive', 'Positive', 'Very Positive', 'Overwhelmingly Positive']])
arr_rating = ordinal_encoder.fit_transform(np.array(list_rating).reshape(-1, 1))
df['rating'] = arr_rating

df['win'] = df['win'].astype(int)
df['mac'] = df['mac'].astype(int)
df['linux'] = df['linux'].astype(int)

df = df.drop(['app_id', 'title', 'date_release', 'rating', 'steam_deck'], axis = 1)

# column_names = ['Game ID', 'Game Title', 'Release Date', 'Does game run on Windows?',
#                 'Does game run on Mac?', 'Does game run on Linux?', 'Average Rating',
#                 'Ratio of positive reviews', '# of user reviews', 'Current price',
#                 'Does game run on Steam Deck?', 'Time to finish main story',
#                 'Time to finish with extras', "tag1", "tag2", "tag3", "tag4", "tag5", "tag6", "tag7"]
# df.columns = column_names
# df = df.drop(['app id', 'Game Title', 'Release Date', 'Average Rating', 'Does game run on Steam Deck?'], axis=1)

normalizer = preprocessing.Normalizer(norm='l2')
df = normalizer.fit_transform(df)

# Create training and test data sets
X_train, X_test = train_test_split(df, test_size=0.2, random_state=0, shuffle=True)


# # # This is our GMM implementation
gmm = GaussianMixture(n_components=2)

gmm.fit(X_train)

labels = gmm.predict(X_train)
# print(labels)
frame = pd.DataFrame(X_train)
frame[458] = labels
print(frame.columns)
# print(frame.columns)

# frame.columns = ['Does game run on Windows?',
#                 'Does game run on Mac?', 'Does game run on Linux?', 'Ratio of positive reviews', '# of user reviews', 'Current price', 'Time to finish main story',
#                 'Time to finish with extras', 'cluster']

# Visualizing GMM despite having multiple parameters using 2 components
pca = PCA(n_components = 2)
reduced_data = pca.fit_transform(frame)
# print(reduced_data)
results = pd.DataFrame(reduced_data, columns = ['pca1', 'pca2'])

dataset_pca = pd.DataFrame(abs(pca.components_), columns=frame.columns, index=['PC_1', 'PC_2'])
# print(dataset_pca)

# Plotting dataset
sns.scatterplot(x = 'pca1', y = 'pca2', hue = frame[458], data = results)
plt.show()

# test_labels = gmm.predict(X_test)
# test_frame = pd.DataFrame(X_test)
# test_frame['cluster'] = test_labels
# test_frame.columns = ['Does game run on Windows?',
#                 'Does game run on Mac?', 'Does game run on Linux?', 'Ratio of positive reviews', '# of user reviews', 'Current price', 'Time to finish main story',
#                 'Time to finish with extras', 'cluster']

from sklearn.metrics import top_k_accuracy_score
from sklearn.metrics import cohen_kappa_score
from sklearn.metrics import v_measure_score

testGMM = GaussianMixture(n_components = 2)
testGMM.fit(X_test)
testLabels = testGMM.predict(X_test)
trainLabels = gmm.predict(X_test)
print(testLabels)
print(trainLabels)

print('Model accuracy score: {0:0.4f}'.format(accuracy_score(testLabels, trainLabels)))
print('Cohen Kappa Score: {0:0.4f}'.format(cohen_kappa_score(testLabels, trainLabels)))
print('V-Measure Score: {0:0.4f}'.format(v_measure_score(testLabels, trainLabels)))
