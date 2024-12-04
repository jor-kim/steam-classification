import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import OrdinalEncoder
from sklearn.naive_bayes import GaussianNB
from sklearn.decomposition import PCA,KernelPCA
import category_encoders as ce
from sklearn.model_selection import cross_val_score



dataset = 'tags_encoded.csv'
df = pd.read_csv(dataset)

df = df.fillna(0)
print(df.isnull().any().any())

# Removed , 'Time to finish 100%' from the end of the list as there is an element mismatch
# column_names = ['Game ID', 'Game Title', 'Release Date', 'Does game run on Windows?',
#                 'Does game run on Mac?', 'Does game run on Linux?', 'Average Rating',
#                 'Ratio of positive reviews', '# of user reviews', 'Current price', 'Does game run on Steam Deck?',
#                 'Time to finish main story','Time to finish with extras', 
#                 'Tag 1', 'Tag 2', 'Tag 3', 'Tag 4', 'Tag 5', 'Tag 6', 'Tag 7',
#                 'Genre 1', 'Genre 2', 'Genre 3']


#df.columns = column_names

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

y = df['rating']
X = df.drop(['app_id', 'title', 'date_release', 'rating', 'steam_deck'], axis=1)

# print(X)

#naive_bayes.fit(X_train, y_train)
# print(df.columns)
# print(X_train.columns)
# print(X_test.columns)
# print(df.info())

categorical = [var for var in X.columns if X[var].dtype=='O']

# print('There are {} categorical variables\n'.format(len(categorical)))

# print('The categorical variables are :\n\n', categorical)

numerical = [var for var in X.columns if X[var].dtype!='O']

# print('There are {} numerical variables\n'.format(len(numerical)))

# print('The numerical variables are :', numerical)

# print(df[categorical].head())

for col in categorical:
    if X[col].isnull().mean()>0:
        print(col, (X[col].isnull().mean()))

encoder = ce.OneHotEncoder(cols= categorical)
X = encoder.fit_transform(X, y)
# print(X_train.shape)
# print(X_test.shape)

X.replace({False: 0, True: 1}, inplace=True)

cols = X.columns

print(X)

from sklearn import preprocessing

# print(X_train)
# print(X_train.shape)

from sklearn.preprocessing import StandardScaler, RobustScaler
ct = ColumnTransformer([
        ('standard_scale', StandardScaler(), ['Day', 'Month', 'Year', 'positive_ratio', 'price_final']),
        ('robust_scale', RobustScaler(), ['user_reviews', 'playtime_main', 'playtime_extras'])
    ], remainder='passthrough')

X = ct.fit_transform(X,y)
X = pd.DataFrame(X, columns=[ct.get_feature_names_out(cols)])
cols = X.columns.values

print(X)
print(cols)

quantile_transformer = preprocessing.QuantileTransformer(random_state=0)
X = quantile_transformer.fit_transform(X, y)
X = pd.DataFrame(X, columns=[cols])

print(X)

#from sklearn.preprocessing import PowerTransformer
#X_train = PowerTransformer(method="box-cox").fit_transform(X_train, y_train)
#X_test = PowerTransformer(method="box-cox").transform(X_test)
#X_train = pd.DataFrame(X_train, columns=[cols])
#X_test = pd.DataFrame(X_test, columns=[cols])

# normalizer = preprocessing.Normalizer(norm='l2')
# X = normalizer.fit_transform(X, y)
# X = pd.DataFrame(X, columns=[cols])

# print(X)

pca = PCA(n_components=100)
pca.fit_transform(X)
component_weights = pca.components_
# Create a mapping between component weights and feature names
feature_weights_mapping = {}
for i, component in enumerate(component_weights):
    component_feature_weights = zip(cols, component)
    sorted_feature_weight = sorted(
        component_feature_weights, key=lambda x: abs(x[1]), reverse=True)
    feature_weights_mapping[f"Component {i+1}"] = sorted_feature_weight

feature_list = list()
for feature, weight in feature_weights_mapping.items():
    feature_list.append(feature)

X = pd.DataFrame(X, columns=feature_list)

print(X)

# print(X_train)
# print(X_test)

from sklearn.feature_selection import SelectKBest
from sklearn.feature_selection import f_classif

from sklearn.feature_selection import RFECV
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0, shuffle=True)

naive_bayes = GaussianNB()

min_features_to_select = 1  # Minimum number of features to consider
clf = LogisticRegression(max_iter=200)
cv = StratifiedKFold(5)

rfecv = RFECV(
    estimator=clf,
    step=1,
    cv=cv,
    scoring="accuracy",
    min_features_to_select=min_features_to_select,
    n_jobs=2,
)
X_train = rfecv.fit_transform(X_train, y_train)

#print(f"Optimal number of features: {rfecv.n_features_}")

#y_pred = rfecv.predict(X_test)

print(X_train)

# Fit the model, predict
from sklearn.naive_bayes import GaussianNB
gnb = GaussianNB()
gnb.fit(X_train, y_train)
y_pred = gnb.predict(X_test)
# Implementing top_k_accuracy_score
import sklearn.metrics

# Check for overfitting
from sklearn.metrics import accuracy_score
from sklearn.metrics import top_k_accuracy_score
from sklearn.metrics import cohen_kappa_score
from sklearn.metrics import v_measure_score
from sklearn.metrics import confusion_matrix
print('Model accuracy score: {0:0.4f}'.format(accuracy_score(y_test, y_pred)))
print('Training set score: {:.4f}'.format(gnb.score(X_train, y_train)))
print('Test set score: {:.4f}'.format(gnb.score(X_test, y_test)))
print(y_test.shape)
cm = confusion_matrix(y_test, y_pred)
cm_matrix = pd.DataFrame(data=cm)


y_test_list = y_test.tolist()
y_pred_list = y_pred.tolist()

y_test_hash = list(map(hash, y_test_list))
y_pred_hash = list(map(hash, y_pred_list))

cm_matrix = pd.DataFrame(data=cm, columns=np.unique(y_test), index=np.unique(y_test))

# Create heatmap
plt.figure(figsize=(8, 6))  # Adjust the size if necessary
sns.heatmap(cm_matrix, annot=True, fmt='d', cmap='Blues', 
            xticklabels=np.unique(y_test), yticklabels=np.unique(y_test), 
            cbar=False, annot_kws={"size": 14})

# Add labels and title
plt.xlabel('Predicted', fontsize=14)
plt.ylabel('True', fontsize=14)
plt.title('Confusion Matrix', fontsize=16)
plt.tight_layout()  # To ensure everything fits without overlap

# Show the plot
plt.show()

sns.heatmap(cm_matrix, annot=True, fmt='d', cmap='YlGnBu')

cross_scores = cross_val_score(gnb, X_train, y_train, cv = 10, scoring='accuracy')

print('Cross-validation scores:{}'.format(cross_scores))
print('Cohen Kappa Score: {0:0.4f}'.format(cohen_kappa_score(y_test[:, 1], y_pred[:, 1])))
#print('Top K Accuracy Score: {0:0.4f}'.format(top_k_accuracy_score(y_test[:, 1], y_pred[:, 1])))
print('V-Measure Score: {0:0.4f}'.format(v_measure_score(y_test[:, 1], y_pred[:, 1])))