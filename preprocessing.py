# importing libraries
import pandas as pd
import scipy
import numpy as np
from sklearn.preprocessing import MinMaxScaler
import seaborn as sns
import matplotlib.pyplot as plt
import re

def findWholeWord(w):
    return re.compile(r'\b({0})\b'.format(w), flags=re.IGNORECASE).search

to_delete = ['soundtrack', 'art book', 'dlc']


df = pd.read_csv('./games_reduced.csv')
#df = df.drop(columns=['delete1', 'delete2'])
#newdf = df[df['title'].str.contains(r'\b({0})\b'.format('bundle'), case=False, regex=True)]
newdf = df[df['title'].str.contains(' - ', case=False, regex=True)]
#newdf = df.sort_values('title')
newdf.to_csv('dash.csv', index=True)