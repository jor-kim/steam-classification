import numpy as np
from sklearn.mixture import GaussianMixture
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import seaborn as sns
import pandas as pd
from sklearn import preprocessing

dataset = "games_final_reduction.csv"
df = pd.read_csv(dataset, header = 0)


column_names = ['Game ID', 'Game Title', 'Release Date', 'Does game run on Windows?',
                'Does game run on Mac?', 'Does game run on Linux?', 'Average Rating',
                'Ratio of positive reviews', '# of user reviews', 'Current price',
                'Does game run on Steam Deck?', 'Time to finish main story',
                'Time to finish with extras']
df.columns = column_names
df = df.drop(['Game ID', 'Game Title', 'Release Date', 'Average Rating', 'Does game run on Steam Deck?'], axis=1)

normalizer = preprocessing.Normalizer(norm='l2')
df = normalizer.fit_transform(df)


# We are training KMeans
kmeans = KMeans(n_clusters = 2)
y = kmeans.fit(df)

pred = kmeans.predict(df)
# print(pred)
# print(pred[pred == 3])
frame = pd.DataFrame(df)
frame['cluster'] = pred
frame.columns = ['Does game run on Windows?',
                'Does game run on Mac?', 'Does game run on Linux?', 'Ratio of positive reviews', '# of user reviews', 'Current price', 'Time to finish main story',
                'Time to finish with extras', 'cluster']


# # This is our GMM implementation
gmm = GaussianMixture(n_components=2)

# print(df)
gmm.fit(df)

labels = gmm.predict(df)
# print(labels)
frame = pd.DataFrame(df)
frame['cluster'] = labels
# print(frame.columns)

frame.columns = ['Does game run on Windows?',
                'Does game run on Mac?', 'Does game run on Linux?', 'Ratio of positive reviews', '# of user reviews', 'Current price', 'Time to finish main story',
                'Time to finish with extras', 'cluster']

# Visualizing GMM despite having multiple parameters
pca_num_components = 2
reduced_data = PCA(n_components = 2).fit_transform(frame)
results = pd.DataFrame(reduced_data, columns = ['pca1', 'pca2'])

sns.scatterplot(x = 'pca1', y = 'pca2', hue = frame['cluster'], data = results)
plt.show()
