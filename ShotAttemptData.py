import pandas as pd
import pyodbc as db
import numpy as np
import math
import matplotlib.animation as anim, matplotlib.pyplot as plt
import csv

sqlConn = db.connect('DRIVER={ODBC Driver 17 for SQL Server};'
                      'SERVER={DESKTOP-4OH6CV0};'
                      'DATABASE={NuggetsData};'
                      'Trusted_Connection=yes;')

shot_attempts = pd.read_csv('Documents\\NuggetsData\\shotattempts2526.csv')
shot_attempts_fix = shot_attempts.rename(columns={shot_attempts.columns[3]: 'HomeAway'})

shot_attempts_fix['HomeAway'] = shot_attempts_fix['HomeAway'].replace('@','Away')
shot_attempts_fix['HomeAway'] = shot_attempts_fix['HomeAway'].fillna('Home')
# home_games = shot_attempts[shot_attempts['HomeAway'] == 'Home']
# away_games = shot_attempts[shot_attempts['HomeAway'] == 'Away']

outcome = shot_attempts_fix['Description']
make_index = outcome.str.find('makes') # starting index value for made shots
miss_index = outcome.str.find('misses') # starting index value for missed shots

shot_attempts_fix['Index'] = make_index + miss_index
shot_attempts_fix['Player'] = shot_attempts_fix.apply(lambda x: x['Description'][:x['Index']], axis=1) # adding player column
# shot_attempts = shot_attempts.drop('Index', axis = 1) # remove index column

makemiss = np.where(shot_attempts_fix['Description'].str.contains('makes'), 'Make', 'Miss') # initializing make/miss column

shot_attempts_fix['MakeMiss'] = makemiss # adding make/miss column

shottype = np.where(shot_attempts_fix['Description'].str.contains('3-pt'), '3PT', '2PT') # initializing shot type column
shot_attempts_fix['ShotType'] = shottype # adding shot type column
twopt = shot_attempts_fix[shot_attempts_fix['ShotType'] == '3PT']
threept = shot_attempts_fix[shot_attempts_fix['ShotType'] == '2PT']

print(shot_attempts_fix)