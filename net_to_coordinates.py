from argparse import ArgumentParser
from pybis import Openbis
import pandas as pd
import numpy as np
import time
import os


#def get_query(input_csv_name):
#    # Read the csv file that contains the entries that need to be newly registered. 'dtype = str()' makes
#    # sure that all values are read as strings (as opposed to float for example). the fillna in the next 
#    # line takes care of the CSV-specific NAs, and there's also an 'ID_across' variable added
#    input_csv = pd.read_csv(input_csv_name, dtype = str)[['RINGNUMBER', 'COLOR_RING', 'MUSEUM_ID', 'ALT_ID', 'UCM_ID', 'Notes', 'SPECIES', # variables required for INDIVIDUAL registration 
#                                                          'DATE','NET', 'LONGITUDE', 'LATITUDE', 'COUNTRY', 'REGION', 'LOCATION', 'PERMIT', 'BLOOD_TAKEN', 'PHOTO_TAKEN', 'RINGER', 'RECORDER', 'SUPERVISOR' , # variables required for OBSERVATION registration 
#                                                          'SAMPLE_LABEL', 'SAMPLE_TYPE', 'SAMPLE_MEDIUM', 'MAX_TEMP']] # variables required for SAMPLE registration
#    input_csv = input_csv.fillna('')
#    return input_csv 

def get_query(input_csv_name):
    # Read the csv file that contains the entries that need to be newly registered. 'dtype = str()' makes
    # sure that all values are read as strings (as opposed to float for example). the fillna in the next 
    # line takes care of the CSV-specific NAs, and there's also an 'ID_across' variable added
    input_csv = pd.read_csv(input_csv_name, dtype = str)[['observation_ID', 'NET', 'LONGITUDE', 'LATITUDE']] # variables required for INDIVIDUAL registration 
    input_csv = input_csv.fillna('')
    return input_csv 

def get_reference(reference_name):
    reference = pd.read_csv(reference_name, dtype = str)[['NET', 'LATITUDE', 'LONGITUDE']]
    return reference

query = get_query('wold_obs_update.csv')
query = get_query('input_test.csv')
reference = get_reference('all_nets.csv')

print(reference)
#for i, row in query.iterrows():
#    query.loc[i, 'LATITUDE'] = reference.loc[reference['NET']== row['NET'], 'LATITUDE'].iloc[0]
#    query.loc[i, 'LONGITUDE'] = reference.loc[reference['NET']== row['NET'], 'LONGITUDE'].iloc[0]

for i, row in query.iterrows():
    #query.loc[i, 'LATITUDE'] = reference.loc[reference['NET']== row['NET'], 'LATITUDE'].iloc[0]
    print(query.loc[i, 'NET'])
    query.loc[i, 'LATITUDE'] = reference.loc[reference['NET']== row['NET'], 'LATITUDE'].iloc[0]
    query.loc[i, 'LONGITUDE'] = reference.loc[reference['NET']== row['NET'], 'LONGITUDE'].iloc[0]



print(query)
query.to_csv('test.csv', index=False)
