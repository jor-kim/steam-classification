import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.naive_bayes import GaussianNB



dataset = 'games_fixed_playtime.csv'
df = pd.read_csv(dataset, header=None)

column_names = ['Game ID', 'Game Title', 'Release Date', 'Does game run on Windows?',
                'Does game run on Mac?', 'Does game run on Linux?', 'Average Rating',
                'Ratio of positive reviews', '# of user reviews', 'Current price',
                'Does game run on Steam Deck?', 'Time to finish main story',
                'Time to finish with extras', 'Time to finish 100%']

df.columns = column_names


X = df.drop(['Average Rating'], axis=1)
y = df['Average Rating']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=0)

naive_bayes = GaussianNB()

#naive_bayes.fit(X_train, y_train)

print(df.info())

categorical = [var for var in df.columns if df[var].dtype=='O']

print('There are {} categorical variables\n'.format(len(categorical)))

print('The categorical variables are :\n\n', categorical)

numerical = [var for var in df.columns if df[var].dtype!='O']

print('There are {} numerical variables\n'.format(len(numerical)))

print('The numerical variables are :', numerical)

print(df[categorical].head())