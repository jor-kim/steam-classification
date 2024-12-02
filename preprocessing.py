# importing libraries
import pandas as pd
import scipy
import numpy as np
from sklearn.preprocessing import MinMaxScaler
import seaborn as sns
import matplotlib.pyplot as plt
import re
import csv
import json

def findWholeWord(w):
    return re.compile(r'\b({0})\b'.format(w), flags=re.IGNORECASE).search

to_delete = ['soundtrack', 'art book', 'dlc']

df = pd.read_csv('./games_fixed_playtimes.csv')
applist = df['app_id'].values.tolist()
apps = list(map(str, applist))
# apps = [str(applist)]
print(apps)
with open('applist.json', 'w', encoding='utf-8') as fout:
          fout.seek(0)
          fout.write(json.dumps(apps, indent=4, ensure_ascii=False))
          fout.truncate()
# new_times = pd.read_csv('./output.csv')
# df['playtime_main'] = new_times['playtime_main']
# df['playtime_extras'] = new_times['playtime_extras']
# df = df.drop(columns=['playtime_completion'])

# df.to_csv('games_fixed_playtimes', index=False)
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
#df = swap_columns(df, 'playtime_main', 'playtime_extras', 'playtime_completion')

#df[::-1].apply(np.sort(['playtime_main', 'playtime_extras', 'playtime_completion']), axis=1)
#print(df)

#newdf.to_csv('just_playtime.csv', index=False)

#with open('playtime_ip.csv') as f_input, open('output.csv', 'w', newline='') as f_output:
 #   csv_input = csv.reader(f_input)
#    header = next(csv_input)
#    csv_output = csv.writer(f_output)
#    csv_output.writerow(header)
#    
#    for row in csv_input:
#        sorted_row = np.array(sorted(map(float, row)))  # convert to integers and sort
#       sorted_row = sorted_row[sorted_row != 0.0]
#        if len(sorted_row) < 2:
#           if len(sorted_row) == 1:
#               sorted_row.resize(2)
#               sorted_row[1] = sorted_row[0]
#            else:
#                sorted_row = [1.0, 1.0]
#        if len(sorted_row) == 3:
#            sorted_row = [sorted_row[0], sorted_row[1]]
#        csv_output.writerow(sorted_row)

#df.to_csv('playtime_ip.csv', index=False)

