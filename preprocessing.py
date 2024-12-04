# importing libraries
import pandas as pd
import scipy
import numpy as np
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
import seaborn as sns
import matplotlib.pyplot as plt
import re
import csv
import json
from itertools import islice

def take(n, iterable):
    """Return the first n items of the iterable as a list."""
    return list(islice(iterable, n))

def findWholeWord(w):
    return re.compile(r'\b({0})\b'.format(w), flags=re.IGNORECASE).search

df = pd.read_csv('./tags_encoded.csv')
num_samples = df.shape[0]
num_features = df.shape[1]

cols = df.iloc[:,14:]
print(cols)
print((num_samples/100))
cols = cols[cols.columns[cols.sum() <= (num_samples/70)]]
print(cols.columns.str)
print(df)
df= df.drop(cols.columns, axis=1)
df.to_csv('tags_encoded_fixed.csv', index=False)
# unique_tags = pd.unique(df[['tag1', 'tag2', 'tag3', 'tag4', 'tag5', 'tag6', 'tag7', 'genre1', 'genre2', 'genre3']].values.ravel('K'))
# tags = df[['tag1', 'tag2', 'tag3', 'tag4', 'tag5', 'tag6', 'tag7', 'genre1', 'genre2', 'genre3']].values
# #freq_encoded = df[['tag1', 'tag2', 'tag3', 'tag4', 'tag5', 'tag6', 'tag7']].map(df[['tag1', 'tag2', 'tag3', 'tag4', 'tag5', 'tag6', 'tag7']].value_counts())
# print(len(unique_tags))
# print(tags)

# onehot_encoder = OneHotEncoder(sparse_output=False, categories=[unique_tags.tolist()])
# encoded = onehot_encoder.fit_transform(np.array(tags.ravel('K')).reshape(-1, 1))
# print(encoded)
# print(encoded.shape)
# encoded = np.array_split(encoded, 10)
# print(encoded)
# print(encoded[0].shape)
# tag_encode = np.zeros((27018, 448))
# for i in range(10):
#     tag_encode += encoded[i]

# tag_encode = np.where(tag_encode != 0, 1, 0)
# print(tag_encode)
# tag_df = pd.DataFrame(tag_encode, columns=unique_tags)
# df = df.drop(['tag1', 'tag2', 'tag3', 'tag4', 'tag5', 'tag6', 'tag7', 'genre1', 'genre2', 'genre3'], axis=1)
# new_df = pd.concat([df, tag_df], axis=1)
# new_df.to_csv('tags_encoded.csv', index=False)

#print(games_df.isnull().sum().sum())

# with open('./redo_games.json', encoding='utf-8') as f:
#     d = json.load(f)
# df = pd.DataFrame(d)
# df = df.transpose()
# df_keys = pd.DataFrame(d.keys(), columns=['app_id'])
# #df = pd.concat([df_keys, df], axis=1)

# df = df.sort_values('name')
# df = df.reset_index()
# print(df)

# tags_dict = df['tags'].values
# tags_top_3 = list()
# for tag in tags_dict:
#     temp = take(7, tag)
#     if (len(temp) == 0):
#         tags_top_3.append(['','','','','','',''])
#         continue
#     temp_len = len(temp)
#     i = 0
#     while len(temp) < 7:
#         temp.append(temp[i%temp_len])
#         i += 1
#     tags_top_3.append(temp)
# print(tags_dict[0])
# print(tags_top_3[0])
# tags_array = np.array(tags_top_3)
# print(tags_array)
# df2 = pd.DataFrame(tags_array, columns=['tag1', 'tag2', 'tag3', 'tag4', 'tag5', 'tag6', 'tag7'])
# #df2.to_csv('tags_redo.csv', index=False)
# games_df = pd.concat([df['index'], df2], axis=1)
# print(games_df)

# not_nan = games_df[~games_df['tag1'].eq('')]
# not_nan = not_nan.rename(columns={'index': 'app_id'})

# #nan = list(map(str,nan['app_id'].tolist()))
# print(not_nan['app_id'].values)
# applist = list(map(np.int64, not_nan['app_id'].values))
# print(applist)

# games_df = pd.read_csv('./genre.csv')
# print(type(games_df['app_id'][0]))
# #games_df = pd.concat([games_df, df2], axis=1)
# taglist = ["tag1","tag2","tag3","tag4","tag5","tag6","tag7"]
# i = 0
# for x in applist:
#     j = 0
#     for tag in taglist:
#         games_df.loc[games_df['app_id'] == x, tag] = not_nan.iloc[i][tag]
#     i += 1
# print(games_df)
# games_df.to_csv('testing.csv', index=False)

# tags_df = pd.read_csv('./tags.csv')
# nan = tags_df[tags_df['tag1'].isna()]
# nan = list(map(str,nan['app_id'].tolist()))
# print(len(nan))
# with open('nan_tags.json', 'w', encoding='utf-8') as f:
#     json.dump(nan, f, ensure_ascii=False, indent=4)
# print(nan)
#.to_json('nan_tags.json', index=False)

# genres = df['genres']
# genres_top_3 = list()
# for genre_list in genres:
#     temp = list()
#     genre_len = len(genre_list)
#     i = 0
#     if (genre_len == 0):
#         genres_top_3.append(['', '', ''])
#         continue
#     while len(temp) < 3:
#         genre = genre_list[i%genre_len]
#         if (genre_len > 3 and (genre == "Indie" or genre == "Free To Play")):
#             i += 1
#             continue
#         temp.append(genre)
#         i += 1
#     genres_top_3.append(temp)
# print(genres[0])
# print(genres_top_3[0])
# genres_array = np.array(genres_top_3)
# print(genres_array)
# df2 = pd.DataFrame(genres_array, columns=['genre1', 'genre2', 'genre3'])

# tags_df = pd.read_csv('./genre.csv')
# nan = tags_df[tags_df['genre1'].isna()]
# nan = list(map(str,nan['app_id'].tolist()))
# i = 0
# for id in nan:
#     print("{0}: {1}".format(i, id))
#     i += 1
# with open('nan_tags.json', 'w', encoding='utf-8') as f:
#     json.dump(nan, f, ensure_ascii=False, indent=4)
# print(nan)
#.to_json('nan_tags.json', index=False)

# games_df = pd.read_csv('./tags.csv')
# games_df = pd.concat([games_df, df2], axis=1)
# print(games_df)
# games_df.to_csv('genre.csv', index=False)

# games_df = pd.read_csv('./games_fixed_playtimes.csv')
# exclude_df = pd.read_json('./scrapper for our info/discarted.json')
# exclude_df = exclude_df.rename(columns={0: 'app_id'})
# print(exclude_df)
# games_df= games_df[~games_df['app_id'].isin(exclude_df['app_id'])]

# exclude_df = pd.read_json('./scrapper for our info/notreleased.json')
# exclude_df = exclude_df.rename(columns={0: 'app_id'})
# games_df= games_df[~games_df.app_id.isin(exclude_df.app_id)]

# games_df.to_csv('games_final_reduction.csv', index=False)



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

