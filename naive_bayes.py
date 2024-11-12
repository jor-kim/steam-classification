import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.naive_bayes import GaussianNB
import category_encoders as ce
from sklearn.model_selection import cross_val_score



dataset = 'games_fixed_playtimes.csv'
df = pd.read_csv(dataset, header=None)

# Removed , 'Time to finish 100%' from the end of the list as there is an element mismatch
column_names = ['Game ID', 'Game Title', 'Release Date', 'Does game run on Windows?',
                'Does game run on Mac?', 'Does game run on Linux?', 'Average Rating',
                'Ratio of positive reviews', '# of user reviews', 'Current price',
                'Does game run on Steam Deck?', 'Time to finish main story',
                'Time to finish with extras']


df.columns = column_names


X = df.drop(['Average Rating'], axis=1)
y = df['Average Rating']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=0)

naive_bayes = GaussianNB()

#naive_bayes.fit(X_train, y_train)
# print(df.columns)
# print(X_train.columns)
# print(X_test.columns)
# print(df.info())

categorical = [var for var in X_train.columns if X_train[var].dtype=='O']

# print('There are {} categorical variables\n'.format(len(categorical)))

# print('The categorical variables are :\n\n', categorical)

numerical = [var for var in X_train.columns if X_train[var].dtype!='O']

# print('There are {} numerical variables\n'.format(len(numerical)))

# print('The numerical variables are :', numerical)

# print(df[categorical].head())

for col in categorical:
    if X_train[col].isnull().mean()>0:
        print(col, (X_train[col].isnull().mean()))

encoder = ce.OneHotEncoder(cols= categorical)
X_train = encoder.fit_transform(X_train)
X_test = encoder.transform(X_test)
# print(X_train.shape)
# print(X_test.shape)

cols = X_train.columns
from sklearn.preprocessing import RobustScaler
scaler = RobustScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
X_train = pd.DataFrame(X_train, columns=[cols])
X_test = pd.DataFrame(X_test, columns=[cols])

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

#sns.heatmap(cm_matrix, annot=True, fmt='d', cmap='YlGnBu')
#print('Cohen Kappa Score: {0:0.4f}'.format(cohen_kappa_score(y_test[:, 1], y_pred[:, 1])))
#cross_scores = cross_val_score(gnb, X_train, y_train, cv = 10, scoring='accuracy')

#print('Cross-validation scores:{}'.format(cross_scores))
# print('Top K Accuracy Score: {0:0.4f}'.format(top_k_accuracy_score(y_test[:, 1], y_pred[:, 1])))
# print('V-Measure Score: {0:0.4f}'.format(v_measure_score(y_test[:, 1], y_pred[:, 1])))