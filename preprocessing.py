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

def swap_columns(data_frame, col1, col2, col3):
    colnames = data_frame.columns.tolist()
    i1, i2, i3 = colnames.index(col1), colnames.index(col2), colnames.index(col3)
    print(np.array([colnames[i3], colnames[i2], colnames[i1]]))
    colnames[i1], colnames[i2], colnames[i3] = np.sort(np.array([colnames[i3], colnames[i2], colnames[i1]]), axis = None)
    return data_frame[colnames]

df = pd.read_csv('./playtime.csv')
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

#colnames = df.columns.tolist()
#i1, i2, i3 = colnames.index('playtime_main'), colnames.index('playtime_extras'), colnames.index('playtime_completion')
#colnames[i3], colnames[i2], colnames[i1]= np.sort([colnames[i1], colnames[i2],colnames[i3]])
df = swap_columns(df, 'playtime_main', 'playtime_extras', 'playtime_completion')

#df[::-1].apply(np.sort(['playtime_main', 'playtime_extras', 'playtime_completion']), axis=1)

#df = df.sort_values(by=['playtime_main', 'playtime_extras', 'playtime_completion'], axis=1, inplace=True)
#print(df)

df.to_csv('playtime_ip.csv', index=False)

