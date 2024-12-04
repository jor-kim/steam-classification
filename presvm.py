import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import re

def preprocess_data(dataset):
    df = pd.read_csv(dataset, header=0)
    
    column_names = ['Game ID', 'Game Title', 'Release Date', 'Does game run on Windows?',
                    'Does game run on Mac?', 'Does game run on Linux?', 'Average Rating',
                    'Ratio of positive reviews', '# of user reviews', 'Current price',
                    'Does game run on Steam Deck?', 'Time to finish main story',
                    'Time to finish with extras']
    
    df.columns = column_names
    df = df.dropna()

    # convert true/false to 1/0
    df['Does game run on Windows?'] = df['Does game run on Windows?'].astype(int)
    df['Does game run on Mac?'] = df['Does game run on Mac?'].astype(int)
    df['Does game run on Linux?'] = df['Does game run on Linux?'].astype(int)
    df['Does game run on Steam Deck?'] = df['Does game run on Steam Deck?'].astype(int)
    
    #print(df.isna().sum())
    df = df.dropna()

    # convert ratings to arbitrary values
    rating_mapping = {
        'Mostly Positive': 75,
        'Very Positive': 85,
        'Positive': 70,
        'Mixed': 50,
        'Negative': 30,
        'Very Negative': 20
    }

    df['Average Rating'] = df['Average Rating'].replace(rating_mapping)
    df['Average Rating'] = pd.to_numeric(df['Average Rating'], errors='coerce')

    df['Average Rating'].fillna(df['Average Rating'].mean(), inplace=True)


    features = ['Average Rating', 'Ratio of positive reviews', '# of user reviews',
                'Current price', 'Time to finish main story', 'Time to finish with extras']
    
    X = df[features]
    #print(X.isna().sum())
    X = X.fillna(X.mean())

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    y = np.where(df['Average Rating'] >= 75, 1, 0)

    # missing_values = df.isnull().sum()
    # print("Missing values in each column:")
    # print(missing_values)


    # retain those indices
    X_train, X_test, y_train, y_test, train_idx, test_idx = train_test_split(
        X_scaled, y, df.index, test_size=0.2, random_state=42)

    return X_train, X_test, y_train, y_test, scaler, df, train_idx, test_idx