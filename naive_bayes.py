import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns



dataset = 'games.csv'
df = pd.read_csv(dataset, header=None)

column_names = ['Game ID', 'Game Title', 'Release Date', 'Does game run on Windows?',
                'Does game run on Mac?', 'Does game run on Linux?', 'Average Rating',
                'Ratio of positive reviews', '# of user reviews', 'Current price',
                'Original price', 'Discount', 'Does game run on Steam Deck?']

df.columns = column_names

print(df.head())