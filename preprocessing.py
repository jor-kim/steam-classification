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


df = pd.read_csv('./games_playtime.csv')
#extradf = pd.read_csv('./extra.csv')
#df['playtime_main'] = float('nan')
#df['playtime_extras'] = float('nan')
#df['playtime_completion'] = float('nan')

#df = df.drop(columns=['index'])
#df['price_final'] = np.where(df['price_final'].astype(float) < df['price_original'].astype(float), df['price_original'], df['price_final'])
#df = df.drop(columns=['price_original'])

#df = df[~df.title.isin(extradf.title)]

#df.to_csv('playtime_ip.csv', index=False)
#newdf = df[df['title'].str.contains(r'\b({0})\b'.format('costume'), case=False, regex=True)]
#newdf = df[df['title'].str.contains('bra', case=False, regex=True)]
#newdf = df.sort_values('title')
#newdf.to_csv('test_hltb.csv', index=False)

print(df.isnull().sum())



