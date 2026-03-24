# Function to link sample IDs with the correct OBS and register them als SAMPLE object

def register_SAMPLE(data, input_csv):
    sample_data = get_data(o, None, ["SAMPLE"])
    sample_data = sample_data.dropna(subset=["sample_ID"]) 
    # Add a 'parent' variable to the input file
    input_csv['parent'] = ''

    for i, row in input_csv.iterrows():
        if row['sample_ID']:
            parent = data.loc[data['RINGNUMBER'] == row['RINGNUMBER'], 'individual_ID'].iloc[0]
            print(parent)
            input_csv.loc[i, 'parent'] = parent
        else:
            parent = data.loc[data['ID_across'] == row['ID_across'], 'individual_ID'].iloc[0]
            input_csv.loc[i, 'parent'] = parent
            print(parent)
    
    obs_to_be_registered = set()
    
    for i, row in input_csv.iterrows():
        if ((sample_data['DATE'] == row['DATE']) & 
        (sample_data['individual_ID'] == row['parent']) & 
        (sample_data['LOCATION'] == row['LOCATION']) & 
        (sample_data['REGION'] == row['REGION']) & 
        (sample_data['LONGITUDE'] == row['LONGITUDE']) & 
        (sample_data['LATITUDE'] == row['LATITUDE']) & 
        (sample_data['COUNTRY'] == row['COUNTRY'])).any():
            print('OBS already_registered', row)   
        else:
            print('register OBS')
            if row['LATITUDE'] == '':
                time.sleep(2) 
                print(row['UCM_ID'])
                location = row['LOCATION']
                location = location + ',' + row['REGION'] + ',' + row['COUNTRY']
                location = geolocator.geocode(location)
                print(location)
                LATITUDE = str(location.latitude)
                LONGITUDE = str(location.longitude)
                obs_to_be_registered.add(tuple([row['RINGNUMBER'], row['COLOR_RING'], row['MUSEUM_ID'], row['ALT_ID'], row['UCM_ID'], row['Notes'], row['SPECIES'], row['DATE'],row['LOCATION'],row['REGION'],row['COUNTRY'],LATITUDE, LONGITUDE, row['ID_across'], row['parent']]))
            else:
                obs_to_be_registered.add(tuple(row.to_list()))
    
    #return obs_to_be_registered
    print('start registering')
    for RN,CR,MUSEUM_ID, UCM_ID, ALT_ID, Notes, SPECIES, DATE, LOCATION, REGION, COUNTRY,LATITUDE, LONGITUDE, ID_across, parent in obs_to_be_registered: 
                new_registration = o.new_object(
                    type       = 'OBSERVATION',
                    space      = 'MATERIALS',
                    experiment = '/MATERIALS/OBSERVATIONS/OBSERVATIONS_EXP_1',
                    parents = [parent],
                    props      = {'date' : DATE,
                                  'location' : LOCATION,
                                  'region' : REGION,
                                  'country' : COUNTRY,
                                  'latitude' : LATITUDE,
                                  'longitude' : LONGITUDE} 
                )
                new_registration.save()