import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from AT_plots import cart2pola, rel2Nest

from statistics import mean

def stats_condition(df, nest, condition, pplot=False, all=True, save_location="C:/Users/frogl/LecunBackup_repo/AntvisBackup/AntTrack/csv/"):
    # delta dist
    # time per frame
    # delta frame
    # speed per frame
    # Above all done prior to trimming and removing gaps
    newdf = df[(df['Nest'] == nest) & (df['Condition'] == condition)]
    unique_ids = np.unique(newdf['ID'])
    
    # create empty df to add to
    outdf_FP = pd.DataFrame({'A' : [np.nan]})
    outdf_FP.dropna().empty
    outdf_FP = outdf_FP.drop('A', axis = 1)
    
    outdf_Trim = outdf_FP.copy(deep=True)
    outdf_TNG = outdf_FP.copy(deep=True)

    #fpchunkDict = outdf_FP.copy(deep=True)
    trimchunkDict =outdf_FP.copy(deep=True)
    trimNGchunkDict = outdf_FP.copy(deep=True)
    
    trimable = False

    # lists
    ids = []

    # values
    framesPerSec = 100
    SecPerFrame = 1/100
    mm2cm = 10

    # bools
    chosenOne = False

    # chosen ids to view plots if all = False
    for id in unique_ids:
        chosenIDS = [268, 289, 295, 296, 350, "268", "289", "295", "296", "350"]
        #if nest == "Wigwam" and id in chosenIDS:
        #    chosenOne = True
   

        ids.append(id)
        usedf = newdf[newdf['ID'] == id].copy()
        usedf = usedf.reset_index()

        maxLen = len(usedf)

        
        fp_x = np.array(usedf['x'])
        fp_y = np.array(usedf['y'])

        ############################################################################# Create the shared Stats

        # difference in frame values - shows if there are missing frames in the tracking
        
        #usedf['DI'] =  usedf['frame'].diff(periods = 1) # -1 compare to next row; 1 compare to previous row
        
        #dx = np.diff(usedf['x'])
        
        #dy = np.diff(usedf['y'])
        
        
        fp_theta, fp_rad = cart2pola(fp_x, fp_y) # x & y in polar coords
        
        #fpdx_theta, fpdy_rad = cart2pola(dx, dy) # difference in x & y in polar coords -> gives heading and distance travelled
        
        usedf['rad'] =  fp_rad
        
        #usedf['theta'] = fp_theta
        #dTheta = np.diff(fp_theta)
        
        #dTheta = np.insert(fpdx_theta, 0, 0)

        #usedf['dTheta'] = dTheta #dTheta
        #usedf['thetaR2N'] =  [rel2Nest(np.rad2deg(theta)) for theta in fp_theta]

        
        #usedf['deltaDist'] = np.sqrt(usedf.loc[:,'x'].diff()**2 + usedf.loc[:,'y'].diff()**2)#np.round(,3)
        #ddx = np.insert(dx, 0, 0)
        #ddy = np.insert(dy, 0, 0)
        #_, usedf['deltaDist'] = cart2pola(ddx, ddy)
        #usedf['distPerFrame_pola'] = cart2pola(np.array(usedf['deltaDist']))
        
        #usedf['accumDist'] = usedf['deltaDist'].cumsum()
        
        #usedf['speed'] = (usedf['deltaDist'] / (SecPerFrame * usedf['DI'])) / mm2cm
        #usedf['accumSpeed'] = usedf['speed'].cumsum() #*#
        
        #usedf['time'] = usedf['frame'] * SecPerFrame
        
        #time = np.array(usedf['frame'])[-1] * SecPerFrame # len(usedf) #usedf['time']
        
        #speeds = np.nan_to_num(np.array(usedf['speed']))#[~np.isnan(usedf['speed'])]
        
        #usedf['meanSpeed'] = np.mean(speeds[1:])#[-1] / len(usedf)#np.array(usedf['frame'])[-1] #len(usedf)


        ### V2 

        #usedf['dx_'] = abs(usedf['x'].diff(periods = 1))
        #usedf['dy_'] = abs(usedf['y'].diff(periods = 1))
        #usedf['dt_'] = usedf['frame'].diff(periods = 1)

        #[~np.isnan(usedf['speed_'])])

        
        
        ###################################################################################### dfs
        # FP rm gaps
        
        #fpf1 = usedf[abs(usedf['DI']) == 1]

        #fpf1['meanSpeed'] = np.mean(np.array(fpf1['speed'])[~np.isnan(fpf1['speed'])])
        
        # Trimmed paths 3cm -> 29 cm
        firstPoint, lastPoint = trimPath(fp_rad, 290, 30)
        if np.isnan(firstPoint):
            continue
        #print(f"{id} [idx] first point {firstPoint} {fp_rad[firstPoint]} last point {lastPoint}   {fp_rad[lastPoint]}")

        trimdf = usedf.truncate(firstPoint, lastPoint)
        trimdf['DI'] =  trimdf['frame'].diff(periods = 1) # -1 compare to next row; 1 compare to previous row

        Thetas, _ = cart2pola(trimdf['x'], trimdf['y'])
        trimdf['theta'] = Thetas
        trimdf['thetaR2N'] =  [rel2Nest(np.rad2deg(theta)) for theta in Thetas]
        

        #if len(trimdf) <=1:               # if there is little to no data for this ant between 3cm and 29 cm, drop and move on
        #    print(id)
        #    continue
        #elif len(usedf) <= 1:
        #    print(id)
        #    continue
        
        #speeds = np.array(trimdf['speed'])[~np.isnan(trimdf['speed'])]
        trimdf['dx'] = trimdf['x'].diff(periods=1)
        trimdf['dy'] = trimdf['y'].diff(periods=1)
        trimdx = np.array(trimdf['dx'])
        trimdx = trimdx[~np.isnan(trimdx)]
        trimdy = np.array(trimdf['dy'])
        trimdy = trimdy[~np.isnan(trimdy)]
        
        #_, trimdf['DistPerFrame'] = cart2pola(np.array(trimdf['dx']), np.array(trimdf['dy'])) # trimdf['theta'], 
        #trimdf['speed'] = (trimdf['DistPerFrame'] / SecPerFrame) / mm2cm #trimdf['deltaDist'][1:] / SecPerFrame np.nan_to_num()
        #speeds = np.nan_to_num(np.array(trimdf['speed']))
        #speeds = np.array(trimdf['speed'])
        #speeds = np.nan_to_num(speeds)
        #trimdf['meanSpeed'] = np.mean(speeds)
        trimdf['deltaDist'] = np.sqrt(trimdf.loc[:,'x'].diff()**2 + trimdf.loc[:,'y'].diff()**2)
        trimdf['deltaDist'] = np.nan_to_num(np.array(trimdf['deltaDist']))
        #usedf['speed'] = (usedf['deltaDist'] / (SecPerFrame * usedf['DI'])) / mm2cm
        
        
        trimdf['speed'] = (trimdf['deltaDist'][1:] / (SecPerFrame * trimdf['DI'])) / mm2cm
        #trimdf['meanSpeed'] = np.mean(np.array(trimdf['speed'])) # [1:]  #np.mean(trimdf['speed'])   np.array(trimdf['speed'])[1:].tolist()
        speeds = np.array(trimdf['speed'])
        speeds = speeds[~np.isnan(speeds)] 
        trimdf['meanSpeed'] = np.mean(speeds) ## remake dtheta
        
        #dTheta , _ = cart2pola(trimdx, trimdy)
        trimdf['dTheta'], _ = cart2pola(trimdf['dx'], trimdf['dy'])
        #print(dTheta)
        
        #print(f"{condition} trimf1 dtheta 0 : ",trimF1dTheta[0])
        #print( np.isnan(trimF1dTheta[0]))
        
        """if np.isnan(): #pd.isna()
            trimdf['dTheta'], _ = cart2pola(trimdx, trimdy)
            #trimf1['trimNG_circR'] = new_circR(np.array(trimF1dTheta))#trimf1['dTheta'])) #[1:] # 
        else:
            trimdf['dTheta'], _ = cart2pola(trimdx, trimdy)"""
        
        
            #trimf1['trimNG_circR'] = new_circR(np.array(trimF1dTheta))
        #dTheta = np.nan_to_num(dTheta)
        #trimdf['dTheta'] = dTheta
        #print(f"{id} dtheta   {dtheta}")
        #trimdtheta_needstart0 =  np.insert(dtheta, 0, 0)
        #print(f"{id}  dtheta with 0 {trimdtheta_needstart0}")
        #trimdf['dTheta'] = trimdtheta_needstart0
        
        #trimdf['dtheta']  = np.nan_to_num(trimdf['dtheta']) #np.insert(theta_trim, 0, 0)
        #trimdf['dtheta'] = trimDTheta
        # replace the accumdist 
        trimdf['accumDist'] = trimdf['deltaDist'][1:].cumsum() #trimdf['deltaDist'][1:].cumsum()#.replace()DistPerFrame
        

        # Trimemd rm gaps
        trimdf['DI'] =  np.nan_to_num(np.array(trimdf['DI']))
        trimf1 = trimdf[abs(trimdf['DI']) == 1]
        #print(f"{id}   dtheta in f1   {np.array(trimf1['dTheta'])}")
        trimF1dTheta = np.array(trimf1['dTheta'])

        
        #trimF1dTheta = trimF1dTheta[~np.isnan(trimF1dTheta)]
        #print(f"{id} fp # frames  {len(usedf)}")
        #print(f"{id} trim # frames  {len(trimdf)}")
        #print(f"{id} trimf1 # frames  {len(trimf1)}")

        #trimf1['dx'] = trimf1['x'].diff(periods=1)
        #trimf1['dy'] = trimf1['y'].diff(periods=1) 
        
        #_, trimf1['deltaDist'] = cart2pola(trimf1['dx'], trimf1['dy'])
        #trimf1['speed_'] = trimf1['dDeltaDist_'] / trimf1['dt_']
        #trimf1['speed'] =  (trimf1['DistPerFrame'] / SecPerFrame) / mm2cm #DistPerFrame  np.nan_to_num()
        #speeds = np.nan_to_num(np.array(trimf1['speed']))
        #trimf1['meanSpeed'] =  mean(np.array(trimf1['speed']).tolist()) #[1:]
        speeds = np.array(trimf1['speed'])
        speeds = speeds[~np.isnan(speeds)]
        trimf1['meanSpeed'] = np.mean(speeds) #[1:]
        #trimf1['accumDist'] = trimf1['deltaDist'].cumsum() #[1:]
        #########################np.mean(np.array(usedf['speed'])[~np.isnan(usedf['speed'])])
        #trimf1['meanSpeed2_'] =  np.mean(np.array(trimf1['speed_'])[~np.isnan(trimf1['speed'])])# 

        ########################################################################################## Straightness Index

        #usedf['fp_StraightnessIDX'], usedf['fp_beeline'] =  StraightnessIndex(np.array(usedf['accumDist']), #[:-1]
        #                       np.array(usedf['x']),
        #                       np.array(usedf['y'])) #np.round(, 3)

        
        #fpf1['fpNG_StraightnessIDX'], fpf1['fpNG_beeline'] =  StraightnessIndex(np.array(fpf1['accumDist']), #[:-1]
        #                       np.array(fpf1['x']),
        #                       np.array(fpf1['y'])) #np.round(, 3)
        
        trimdf['trim_StraightnessIDX'], trimdf['trim_beeline'] = StraightnessIndex(np.array(trimdf['accumDist']),#[:-1], #*#
                               np.array(trimdf['x']),
                               np.array(trimdf['y'])) #np.round(, 3)

        trimf1['trimNG_StraightnessIDX'], trimf1['trimNG_beeline'] = StraightnessIndex(np.array(trimf1['accumDist']),#[:-1], #*#
                               np.array(trimf1['x']),
                               np.array(trimf1['y'])) #np.round(, 3)        
        # Circ_R
        #print(f"{id}  b4 circr   ALL: {np.array(trimf1['dTheta'])}    [1:] :{np.array(trimf1['dTheta'])[1:]} ")
        
        #usedf['fp_circR'] = new_circR(np.array(usedf['dTheta']))
        #fpf1['fpNG_circR'] = new_circR(np.array(fpf1['dTheta'])

        #trimdf['trim_circR'] = new_circR(np.array(trimdf['dTheta'][1:])) # [1:]
        trimdf['trim_circR'] = new_circR(np.array(trimdf['dTheta'][1:])) # [1:]

        #if np.isnan(np.array(trimf1['dTheta'])[0]): #pd.isna()
        if np.isnan(np.array(trimf1['dTheta'])[0]): #pd.isna()
            #trimf1['trimNG_circR'] = new_circR(np.array(trimf1['dTheta'])[1:])
            trimf1['trimNG_circR'] = new_circR(np.array(trimf1['dTheta'])[1:])
            #trimf1['trimNG_circR'] = new_circR(np.array(trimF1dTheta))#trimf1['dTheta'])) #[1:] # 
        else:
            #trimf1['trimNG_circR'] = new_circR(np.array(trimf1['dTheta']))
            trimf1['trimNG_circR'] = new_circR(np.array(trimf1['dTheta']))
        #trimf1['trimNG_circR'] = new_circR(np.array(trimf1['dTheta'])[1:])
        

        #################################################################################### Chunk paths  2cm chunks

        # FP
        """#print(id,"len accumdist: ", len(np.array(usedf['accumDist'])))
        if len(np.array(usedf['accumDist'])) >2: # 3194
            #print("usedf")
            fp_chunkx, fp_chunky = slimChunking(np.array(usedf['accumDist']), np.array(usedf['x']), np.array(usedf['y']))#fp_x, fp_y)
            #print(type(fp_chunkx), fp_chunkx)
            if not isinstance(fp_chunkx, np.ndarray):
                fp_chunkx = [fp_chunkx] # if output is not in array, put it in one
                fp_chunky =  [fp_chunky]
            #else:
               # fp_chunkx = fp_chunkx
               # fp_chunky = fp_chunky
            #print(f"len fp chunkx  {len(fp_chunkx)}") # 61
            #print(f"len of fp_chunkx   {fp_chunkx}")
            fp_chunkx = np.insert(fp_chunkx, 0, np.array(usedf['x'])[0])
            fp_chunky = np.insert(fp_chunky, 0, np.array(usedf['y'])[0])

            #if len(fp_chunkx) <2 or not isinstance(fp_chunkx, list):
            #    continue
            #print(f"len of fp_chunkx   {fp_chunkx}")
            fp_chunkx = np.array(fp_chunkx)
            #print(f"len fp chunkx array {len(fp_chunkx)}, {fp_chunkx}")
            fp_chunky = np.array(fp_chunky)
            #if len(fp_chunkx) <=1:
            #    fp_chunkDX = np.array([0])
            #    fp_chunkDY = np.array([0])
            fp_chunkDX = np.diff(fp_chunkx)
            #print(f"fp chunkx diff len  {len(fp_chunkDX)}")
            fp_chunkDY = np.diff(fp_chunky)
            #print(id, len(fp_chunkx))
            if len(fp_chunkx) >1:
                fp_chunkTheta, fp_chunkR = cart2pola(fp_chunkx, fp_chunky)
                fp_chunkDtheta, fpchunkDr = cart2pola(fp_chunkDX, fp_chunkDY)
                fp_chunkCIRCR = new_circR(np.array(fp_chunkDtheta)) 
                
                fp_chunk = {'ID' : id,'fp_chunkTheta' : fp_chunkDtheta, 'fp_chunkR' : fpchunkDr, 'fp_chunkCIRCR' : fp_chunkCIRCR}
                fp_chunk = pd.DataFrame.from_dict(fp_chunk)
                fpchunkDict = pd.concat([fpchunkDict, fp_chunk], ignore_index=True)
            else:
                #print('else fp')
                fp_chunk = {'ID' : [id],'fp_chunkTheta' : [np.nan], 'fp_chunkR' : [np.nan], 'fp_chunkCIRCR' : [np.nan]}
        else:
                #print('else fp')
                fp_chunk = {'ID' : [id],'fp_chunkTheta' : [np.nan], 'fp_chunkR' : [np.nan], 'fp_chunkCIRCR' : [np.nan]}
        """
        
        # Trim
        if len(np.array(trimdf['accumDist'])) > 2:
            #print("trimdf")
            trim_chunkx, trim_chunky = slimChunking(np.array(trimdf['accumDist']), np.array(trimdf['x']), np.array(trimdf['y']))
            #print(f"{id}   x : {trim_chunkx}   y {trim_chunky}")
            trim_chunkx = np.insert(trim_chunkx, 0, np.array(trimdf['x'])[0])
            trim_chunky = np.insert(trim_chunky, 0, np.array(trimdf['y'])[0])
            if not isinstance(trim_chunkx, np.ndarray):
                trim_chunkx = [trim_chunkx]
                trim_chunky = [trim_chunky]
            #print(f"trim_chunkx  {type(trim_chunkx)} {trim_chunkx}")
            trim_chunkx = np.array(trim_chunkx)
            trim_chunky = np.array(trim_chunky)

            #print(f"trim_chunkx  {type(trim_chunkx)} {trim_chunkx}")
            #if len(trim_chunkx) <=1:
            #    fp_chunkDX = np.array([0])
            #    fp_chunkDY = np.array([0])
            if len(trim_chunkx) >2:
                trim_chunkDX = np.diff(trim_chunkx)
                trim_chunkDY = np.diff(trim_chunky)
            else:
                trim_chunkDX = [np.nan]
                trim_chunkDY = [np.nan]
            
            #print(id, len(trim_chunkx))
            
            
            if len(trim_chunkx) >2:
                #TrimchunkTheta, trimchunkR = cart2pola(trim_chunkDX, trim_chunkDY)#trim_chunkDY)#cart2pola(trim_chunkx, trim_chunky) # cart2pola(trim_chunkx, trim_chunky)#
                #TrimchunkTheta, trimchunkR = cart2pola(trim_chunkDX, trim_chunkDY)
                TrimchunkTheta, trimchunkR = cart2pola(trim_chunkx, trim_chunky)
                trimxt, trimyr = cart2pola(trim_chunkDX, trim_chunkDY)
                trimChunkheading = np.insert(trimxt, 0, 0)
                #print(len(TrimchunkTheta), len(trimchunkR), len(trimxt))
                #trimChunkCIRCR =  new_circR(np.array(TrimchunkTheta))
                trimChunkCIRCR =  new_circR(np.array(trimxt))
                
                trim_chunk = {'ID' : id, 'TrimchunkTheta' : TrimchunkTheta, 'trimchunkR' : trimchunkR, 'headings':trimChunkheading,'trimChunkCIRCR' : trimChunkCIRCR, 'chunkX' : trim_chunkx, 'chunkY' :trim_chunky}#, "trimxt": trimxt, "trimyr": trimyr}
                trimable = True
            else:
                #print('else trim')
                trim_chunk = {'ID' : [id], 'TrimchunkTheta' : [np.nan], 'trimchunkR' : [np.nan], 'headings' :[np.nan] , 'trimChunkCIRCR' : [np.nan], 'chunkX' : [np.nan], 'chunkY' :[np.nan]}
        else:
            #print('else trim')
            trim_chunk = {'ID' : [id], 'TrimchunkTheta' : [np.nan], 'trimchunkR' : [np.nan], 'headings' : [np.nan],'trimChunkCIRCR' : [np.nan], 'chunkX' : [np.nan], 'chunkY' :[np.nan]}
            #,"trim_chunkDX" : trim_chunkDX, "trim_chunkDY" : trim_chunkDY}
        trim_chunk = pd.DataFrame.from_dict(trim_chunk)
        trimchunkDict = pd.concat([trimchunkDict, trim_chunk], ignore_index = True)
        #print(list(trimchunkDict))

                
            
                
                
        # Trim NG
        #print("Trim NG")
        if len(np.array(trimf1['accumDist'])) >1: # get_chunkedPath #[1:]
            trimNG_chunkx, trimNG_chunky = slimChunking(
                np.array(trimf1['accumDist']), np.array(trimf1['x']), np.array(trimf1['y'])) # chunk the path #[1:])
            #trimNG_chunkx = np.insert(trimNG_chunkx, 0, np.array(trimf1['x'])[0])
            #trimNG_chunky = np.insert(trimNG_chunky, 0, np.array(trimf1['y'])[0])
            # np.insert(X, 0, 6., axis=0)
            trimNG_chunkx = np.insert(trimNG_chunkx, 0, np.array(trimdf['x'])[0])
            trimNG_chunky = np.insert(trimNG_chunky, 0, np.array(trimdf['y'])[0])
            trimNG_chunkx = np.array([trimNG_chunkx]) # turn to array for calcs
            trimNG_chunky = np.array([trimNG_chunky])
            #print(id, "x: ", trimNG_chunkx, "y:", trimNG_chunky)
            
            trimNG_chunkXD = np.diff(trimNG_chunkx) # arrow direction # get the headings
            trimNG_chunkYD = np.diff(trimNG_chunky) # arrow direction

            if len(trimNG_chunkx) >1:
                trimNGchunkTheta = []
                trimNGchunkR = []

                trimNGchunkTheta, trimNGchunkR = cart2pola(trimNG_chunkXD, trimNG_chunkYD) # convert to polar coords

                #print(f"Ant {id}  trimNGchunkTheta {np.array(trimNGchunkTheta).T} len{len(trimNGchunkTheta)}  trimNGchunkR {trimNGchunkR}  len{len(trimNGchunkR)}")
                
                trimNGchunkCIRCR = new_circR(trimNGchunkTheta)#np.array(trimNGchunkTheta)) # calc circ_r
                #trimNGchunkTheta, trimNGchunkR
                trimng = {'ID' : id,'trimNGchunkTheta': trimNGchunkTheta, 'trimNGchunkR': trimNGchunkR, 'triNGchunkCIRCR' : trimNGchunkCIRCR, 'trimChunkx': trimNG_chunkXD, 'trimchunky': trimNG_chunkYD}
                trimng = pd.DataFrame.from_dict(trimng)
                trimNGchunkDict = pd.concat([trimNGchunkDict, trimng], ignore_index=True) #*#
            else:
                #print('else trim')
                trimng = {'ID' : [id], 'TrimchunkTheta' : [np.nan], 'trimchunkR' : [np.nan], 'headings' :[np.nan] , 'trimChunkCIRCR' : [np.nan], 'trimChunkx' : [np.nan]}
        else:
            #print('else trim')
            trimng = {'ID' : [id], 'TrimchunkTheta' : [np.nan], 'trimchunkR' : [np.nan], 'headings' : [np.nan],'trimChunkCIRCR' : [np.nan], 'trimchunky' : [np.nan]}

                
        ######################################################################################### PLOTS
        
        if pplot and trimable: # and trimable and id !='552':
            #print("plottable", id)
            fig, axs = plt.subplots(1, 1, figsize=(10, 10), subplot_kw={'projection': 'polar'}, layout='constrained')
            
            # trimchunkDict
            chunkdist = [c for c in np.array(trim_chunk['trimchunkR'])] # *10 #
            #chunkdist = [c for c in np.array(trimyr[1:])]
            
            rf1 = [r for r in np.array(trimdf['rad'])] # *10
            r_trim = np.array(trimdf['rad'])
            axs.set_ylim(0, 300)
            #print(f" trim chunk plots. what are the red vals")
            #print("Theta (direction)",np.array(trim_chunk['TrimchunkTheta']))
            #print("rads (distance)",chunkdist)
            
            axs.plot(np.array(trimdf['theta']), r_trim, alpha=0.3,c='dimgray')
            axs.scatter(np.array(trimdf['theta']), rf1, alpha=0.7,c='k') # fine  # theta # R2N
            axs.plot(np.array(usedf['theta']), np.array(usedf['rad']), alpha = 0.3, c='c')
            
            axs.scatter(np.array(trim_chunk['TrimchunkTheta']), chunkdist, alpha=0.7, marker='$o$',s= 60, c= 'red') # 
            
            #axs.plot(np.array(trimng['trimNGchunkTheta']), chunkdist, alpha=0.2,  c= 'mediumvioletred')
            
            
            fakethetas3 = np.arange(0, 2*np.pi, 0.1)
            FakeR3 = np.full((len(fakethetas3)), 30)
            axs.plot(fakethetas3,FakeR3,'y')
            
            fakethetas29 = np.arange(0, 2.5*np.pi, 0.1)
            FakeR29 = np.full((len(fakethetas29)), 290)
            axs.plot(fakethetas29,FakeR29,'y')
            """
            (np.array(trim_chunk['TrimchunkTheta'][1:])
            chunkdist[1:]
            trimxt
            trimyr
            """
            #print(len(trim_chunk['TrimchunkTheta']), len(chunkdist))
            axs.quiver(np.array(trim_chunk['TrimchunkTheta'][1:]),#[1:],  # x  
                chunkdist[1:],#[1:],      # y
                trim_chunkDX,#[1:],    # U [0] trim_chunk    trim_chunkDX  trim_chunkDY
                trim_chunkDY,#[1:],
                alpha = 0.3,
                color = "mediumvioletred"
                )
            #axs.grid(False)
            plt.title(f"{nest} {condition} {id}")
            plt.savefig(save_location+f"{nest}_{condition}_{id}_PathAndChunked.jpg", dpi=300)
            #plt.show()

        
        #outdf_FP = pd.concat([outdf_FP, usedf])
        outdf_Trim = pd.concat([outdf_Trim, trimdf])
        outdf_TNG = pd.concat([outdf_TNG, trimf1])
                 
    return outdf_Trim, outdf_TNG, trimchunkDict, trimNGchunkDict # #outdf_FP, fpchunkDict




def get_chunkedPath(accumulatedDist:list, x, y, chunksize=20):
    accumulatedDist = accumulatedDist[~np.isnan(accumulatedDist)]

    oldr = 0
    start = 0
    dist_trav_chunk = 0
    chunkedPath2cm = []               # to contain (theta, r) at 2cm intervals
    numPoints = np.floor(accumulatedDist[-1]/chunksize) # how mancy chunks of 2cm
    newx = []
    newy = []
    for idx, p in enumerate(accumulatedDist[0:]):  # 1. what we are iterating through    2. start index
        if oldr == 0:
            oldr = p                   # get the first radius position

        # find next point 2cm away

        if abs(abs(p) - abs(oldr)) >= chunksize:          # if the difference between the current position and the last logged pos is greater or equal to 2cm (20 radians)/ our chunk size

            newx.append(x[idx])
            newy.append(y[idx])
            oldr = p
            dist_trav_chunk += (p-oldr)
        idx +=1
    return np.array(newx), np.array(newy)

def chunkLikeCorn(cumPathLength:list, x, y, threshold=20):
    cumPathLength = cumPathLength[~np.isnan(cumPathLength)]

    selectedIndecies = []
    fchunkidxs = np.where(cumPathLength > threshold)
    startidx = fchunkidxs[0][0]

    if isinstance(startidx, np.int64):
        currentVal = cumPathLength[startidx]
        selectedIndecies.append(startidx)
        for i in range(startidx+1, len(cumPathLength)):#-1):

            if abs(cumPathLength[i]) >= (abs(currentVal)+threshold):
                currentVal = cumPathLength[i]
                selectedIndecies.append(i)
    else:
        print("VALUES ERROR ON START IDX")
    newx = x[selectedIndecies]
    newy = y[selectedIndecies]
    return np.array(newx), np.array(newy)

def slimChunking(cumPathLength, x, y, threshold=20):
    #cumPathLength = cumPathLength[~np.isnan(cumPathLength)]
    #cumPathLength = cumPathLength[np.isnan(cumPathLength)] =0
    cumPathLength = np.nan_to_num(cumPathLength)
    selectedIDXs = []
    if cumPathLength[-1] < threshold:
        #return x[0], y[0]
        return x, y
    startIDX = np.where(cumPathLength >= threshold)[0][0]
    selectedIDXs.append(startIDX)
    currentVal = cumPathLength[startIDX]
    

    for i in range(startIDX+1, len(cumPathLength+1)):# [1, 2, 3, 4, 5]
        #if abs(cumPathLength[i]) >= abs(currentVal)+threshold:
        if cumPathLength[i] >= currentVal+threshold:
            currentVal = cumPathLength[i]
            selectedIDXs.append(i)
    return x[selectedIDXs], y[selectedIDXs] # add first coord to fron of these lists.



def trimPath(rad, big:int, smol:int):

    if max(rad) > big:                      # last datapoint when ant crosses the 29cm boundry
        distBigger29 = np.where(rad>big) # elements which are smaller than big # >
        lastpoint = distBigger29[0][0] -1#-1 #indexing to match cornelia
        
    elif max(rad)<= big:
        lastpoint = len(rad)-1
    
    if max(rad) > smol:                        # first data point when ant crosses the 3cm boundry
        distsmoler3 = np.where(rad>smol)
        firstPoint = distsmoler3[0][0] #-1# 0
        
    else: # if the biggest val in rad is not bigger than smol, the path is only 3cm or less. keep the full path.
        firstPoint = np.nan #0
    
    return firstPoint, lastpoint



def new_circR(alpha, w=None, d=0, dim=0):
    """
    alpha : sample of angles in radians
    w : number of incidences if data binned. 
    d : spacing of bin centers 
    dim : compute along this dimension. we want the first non-zero element

    this function is not going to be used on binned data
    """

    if w is None:
        w = np.ones_like(alpha)
    w = np.array(w)

    k = np.exp(1j*alpha) # different variation  of exp? - math, math & cmath
    r = np.sum(np.multiply(w, k), axis=dim) # weighted sum of cos & sin of angles.
    # obtain length
    #r = np.single(abs(r)) / sum(w, dim)
    r = abs(r) / sum(w, dim)

    # if bin spacing - apply coorection factor to correct for bias in estimation of r
    if d != 0:
        c = d/2/np.sin(d/2)
        r = c*r
    return r



def StraightnessIndex(accumlativeDist, x, y):
    total_dist_travelled = accumlativeDist[np.logical_not(np.isnan(accumlativeDist))][-1]
    beeline = ((x[-1] - x[0])**2 + (y[-1] - y[0])**2)**0.5
    return beeline / total_dist_travelled, beeline
    