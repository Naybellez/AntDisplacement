import pandas as pd


def addCols2DF(df, file_name=None,**kwargs):
    # add the vid ID to the df
    # add any other columns to df with kwargs. e.g. weather='Rain'
    # format is for Tidy Data
    if file_name is not None:
        fileID = file_name[5:8]
        id = pd.DataFrame([fileID])
    for key, val in kwargs.items():
        df.insert(loc=0, column=key, value=val)
        # fill all rows with the same val
        df[key].fillna(val, inplace=True)



def merging2onedf(folder, **kwargs):
    # for reading in csvs.
    # turning to pandas df
    # option to add additional cols using above function ' addCols2DF '
    df_list = []
    for file in os.listdir(folder):
        if 'csv' in file:
            df = pd.read_csv(folder+file)
            for key, val in kwargs.items():
                df.insert(loc=0, column=key, value=val)
                # fill all rows with the same val
                df[key].fillna(val, inplace=True)
            df_list.append(df)
    df_all = pd.concat(df_list)
    return df_all


def centerOnLoc(dataframe, xname='x', yname='y', outxname='new_x', outyname='new_y', foodcenter=(795, 707)):
    df = dataframe.copy()
    coords = zip(df[xname], df[yname])
    newx = []
    newy = []
    
    for coord in coords:
        x = coord[0] - foodcenter[0]
        y= coord[1] - foodcenter[1]
        newx.append(x)
        newy.append(y)
        
    df[outxname] = newx
    df[outyname] = newy
    return df