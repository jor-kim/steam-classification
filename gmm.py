import numpy as np
from sklearn.mixture import GaussianMixture
import matplotlib.pyplot as plt

X, y = GaussianMixture.make_blobs(n_samples=300, centers=3, random_state=0, cluster_std=0.6)

gmm = GaussianMixture(n_components=3, random_state=0)
gmm.fit(X)

labels = gmm.predict(X)

plt.scatter(X[:, 0], X[:, 1], c=labels, s=40, cmap='viridis')
plt.show()