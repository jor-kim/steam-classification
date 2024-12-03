import hdbscan
import numpy as np

X = np.random.rand(100, 2)

clusterer = hdbscan.HDBSCAN(min_cluster_size = 5)

clusterer.fit(X)

labels = clusterer.labels_

probabilities = clusterer.probabilities_

print("Number of clusters:"), len(set(labels)) - (1 if -1 in labels else 0) 
