import pandas as pd
from argparse import ArgumentParser
import os

def get_reference(reference_name):
    reference_input = pd.read_csv(reference_name, dtype = str)[['NET', 'LATITUDE', 'LONGITUDE']]
    reference = dict()

    for i, row in reference_input.iterrows():
        key = row['NET']
        value = [row['LATITUDE'], row['LONGITUDE']]
        reference[key] = value

    return reference

def add_coordinates(input_csv_name):
    input_csv = pd.read_csv(input_csv_name, dtype = str)[['NET']] 

    for i, row in input_csv.iterrows():
        if row['NET'] in reference.keys():
            print(row['NET'])
            input_csv.loc[i, 'LONGITUDE'] = reference[row['NET']][1]
            input_csv.loc[i, 'LATITUDE'] = reference[row['NET']][0]
        else:
            print(row['NET'], 'FUCK')
    return input_csv

parser = ArgumentParser(description='ref-query parser')
parser.add_argument('-r', '--reference', type=str, help='reference file (e.g., Net_numbers.txt)')
parser.add_argument('-q', '--query', type=str, default=None, help='query file (a csv file containing the net numbers of the observations)')
args = parser.parse_args()

reference = get_reference(args.reference)
input_csv = add_coordinates(args.query) # ask why I can't use `args.input_csv` directly here
input_csv.to_csv(os.path.splitext(args.query)[0] + '.with_coordinates.csv')
