import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from AT_plots import cart2pola, rel2Nest
from statistics import mean
import openpyxl


def stats_condition_CorneliaVals(df, nest, condition, pplot=False, all=True, save_location="C:/Users/frogl/LecunBackup_repo/AntvisBackup/AntTrack/csv/"):
    # delta dist
    # time per frame
    # delta frame
    # speed per frame
    # Above all done prior to trimming and removing gaps
    newdf = df[(df['Nest'] == nest) & (df['Condition'] == condition)]
    unique_ids = np.unique(newdf['ID'])
    
    # create empty df to add to
    outdf = pd.DataFrame({'A' : [np.nan]})
    outdf.dropna().empty
    outdf= outdf.drop('A', axis = 1)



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
        #print("Checking IDS", condition, nest, type(id))
        chosenIDS = [268, 289, 295, 296, 350, "268", "289", "295", "296", "350"]
        N2R0_problemIds = [150, 151, 152]
        #if nest == "Wigwam" and id in chosenIDS:
        #    chosenOne = True
        if condition == "Unfamilar FV" and nest == 'Wigwam' and str(id) == "367":
            continue
        elif condition == "Route 0m ZV" and nest == "NewNest" and id == "150":
            print(f"Skipping {id}")
            continue
        elif condition == "Route 0m ZV" and nest == "NewNest" and id == "151":
            print(f"Skipping {id}")
            continue
        elif condition == "Route 0m ZV" and nest == "NewNest" and id == "152":
            print(f"Skipping {id}")
            continue
        elif condition == "On-route 2 ZV" and nest == "NewNest" and str(id) == "598":
            continue
        elif condition == "Off-route 1 ZV" and nest == "NewNest" and str(id) == "592":
            continue
   

        ids.append(id)
        usedf = newdf[newdf['ID'] == id].copy()
        usedf = usedf.reset_index()

        maxLen = len(usedf)

        
        fp_x = np.array(usedf['x'])
        fp_y = np.array(usedf['y'])

        ############################################################################# Create the shared Stats

        fp_theta, fp_rad = cart2pola(fp_x, fp_y) # x & y in polar coords

        usedf['rad'] =  fp_rad

        ###################################################################################### dfs

        
        # Trimmed paths 3cm -> 29 cm
        firstPoint, lastPoint = trimPath(fp_rad, 290, 30)
        if np.isnan(firstPoint):
            continue
        if np.isnan(lastPoint):
            continue
        #print(f"{id} [idx] first point {firstPoint} {fp_rad[firstPoint]} last point {lastPoint}   {fp_rad[lastPoint]}")

        trimdf = usedf.truncate(firstPoint, lastPoint)
        trimdf['DI'] =  trimdf['frame'].diff(periods = 1) # -1 compare to next row; 1 compare to previous row

        Thetas, _ = cart2pola(trimdf['x'], trimdf['y'])
        trimdf['theta'] = Thetas
        trimdf['thetaR2N'] =  [rel2Nest(np.rad2deg(theta)) for theta in Thetas]

        trim_thetaR2N =  [rel2Nest(np.rad2deg(theta)) for theta in Thetas]
        trim_finalpointRel2Nest = trim_thetaR2N[-1]
        trim_finalpoint_theta = Thetas[-1]
        #trim_finalpointRel2Nest = rel2Nest(trim_finalpoint)


        """trimdf['dx'] = trimdf['x'].diff(periods=1)
        trimdf['dy'] = trimdf['y'].diff(periods=1)
        trimdx = np.array(trimdf['dx'])
        trimdx = trimdx[~np.isnan(trimdx)]
        trimdy = np.array(trimdf['dy'])
        trimdy = trimdy[~np.isnan(trimdy)]"""

        
        #dTheta = np.diff(fp_theta)
        #dTheta = np.insert(dx_theta, 0, 0)
        #trimdf['dTheta'] = dTheta 

        trimdf['deltaDist'] = np.sqrt(trimdf.loc[:,'x'].diff()**2 + trimdf.loc[:,'y'].diff()**2)
        trimdf['deltaDist'] = np.nan_to_num(np.array(trimdf['deltaDist']))

        trimdf['accumDist'] = trimdf['deltaDist'].cumsum()

        trimdf['speed'] = (trimdf['deltaDist'] / (SecPerFrame * trimdf['DI'])) / mm2cm
        trimSpeeds = (trimdf['deltaDist'] / (SecPerFrame * trimdf['DI'])) / mm2cm
        trimMeanSpeeds = np.mean(trimSpeeds)
        #trimdf['accumSpeed'] = trimdf['speed'].cumsum() #*#

        trimdf['DI'] =  np.nan_to_num(np.array(trimdf['DI']))
        trimf1 = trimdf[abs(trimdf['DI']) == 1]
        trimf1_theta = trimf1['theta']
        
      
        trimf1['dx'] = trimf1['x'].diff(periods=1)
        trimf1['dy'] = trimf1['y'].diff(periods=1)
        trimdx = np.array(trimf1['dx'])
        trimdx = trimdx[~np.isnan(trimdx)]
        trimdy = np.array(trimf1['dy'])
        trimdy = trimdy[~np.isnan(trimdy)]

        dx_theta, fpdy_rad = cart2pola(trimdx, trimdy) # difference in x & y in polar coords -> gives heading and distance travelled

        dTheta = np.diff(trimf1_theta)
        dTheta = np.insert(dx_theta, 0, 0)

        #print('dx_theta', dx_theta)
        #    trimNG_circR = new_circR(np.array(dTheta))
        dTheta = np.array(dTheta)
        dTheta = dTheta[~np.isnan(dTheta)]
        trimNG_circR = new_circR(dTheta)#(dx_theta) #(dx_theta) ## dTheta)


        #trimF1dTheta = np.array(trimf1['dTheta'])

        speeds = np.array(trimf1['speed'])
        speeds = speeds[~np.isnan(speeds)]
        #trimf1['meanSpeed'] = np.mean(speeds) #[1:]
        trimf1_meanSpeed = np.mean(speeds) #[1:]

        trim_StraightnessIDX, trim_beeline = StraightnessIndex(np.array(trimdf['accumDist']),#[:-1], #*#
                               np.array(trimdf['x']),
                               np.array(trimdf['y'])) #np.round(, 3

        #################################################################################### Chunk paths  2cm chunks

        # Trim
        if len(np.array(trimdf['accumDist'])) > 2:
            #print("trimdf")
            trim_chunkx, trim_chunky = slimChunking(np.array(trimdf['accumDist']), np.array(trimdf['x']), np.array(trimdf['y']))
            trim_chunkx = np.insert(trim_chunkx, 0, np.array(trimdf['x'])[0])
            trim_chunky = np.insert(trim_chunky, 0, np.array(trimdf['y'])[0])
            if not isinstance(trim_chunkx, np.ndarray):
                trim_chunkx = [trim_chunkx]
                trim_chunky = [trim_chunky]
            trim_chunkx = np.array(trim_chunkx)
            trim_chunky = np.array(trim_chunky)

            if len(trim_chunkx) >2:
                trim_chunkDX = np.diff(trim_chunkx)
                trim_chunkDY = np.diff(trim_chunky)
            else:
                trim_chunkDX = [np.nan]
                trim_chunkDY = [np.nan]
                        
            
            if len(trim_chunkx) >2:
                TrimchunkTheta, trimchunkR = cart2pola(trim_chunkx, trim_chunky)
                trimxt, trimyr = cart2pola(trim_chunkDX, trim_chunkDY)
                trimChunkheading = np.insert(trimxt, 0, 0)
                trimChunkCIRCR =  new_circR(np.array(trimxt))
                
                #trim_chunk = {'ID' : id, 'TrimchunkTheta' : TrimchunkTheta, 'trimchunkR' : trimchunkR, 'headings':trimChunkheading,'trimChunkCIRCR' : trimChunkCIRCR, 'chunkX' : trim_chunkx, 'chunkY' :trim_chunky}#, "trimxt": trimxt, "trimyr": trimyr}
                trimable = True
            else:
                #print('else trim')
                #trim_chunk = {'ID' : [id], 'TrimchunkTheta' : [np.nan], 'trimchunkR' : [np.nan], 'headings' :[np.nan] , 'trimChunkCIRCR' : [np.nan], 'chunkX' : [np.nan], 'chunkY' :[np.nan]}
                pass
        #else:
        #    #print('else trim')
        #    trim_chunk = {'ID' : [id], 'TrimchunkTheta' : [np.nan], 'trimchunkR' : [np.nan], 'headings' : [np.nan],'trimChunkCIRCR' : [np.nan], 'chunkX' : [np.nan], 'chunkY' :[np.nan]}
        #    #,"trim_chunkDX" : trim_chunkDX, "trim_chunkDY" : trim_chunkDY}
        #trim_chunk = pd.DataFrame.from_dict(trim_chunk)
        #trimchunkDict = pd.concat([trimchunkDict, trim_chunk], ignore_index = True)
        #print(list(trimchunkDict))

                
        ######################################################################################### PLOTS
        
        if pplot and trimable: # and trimable and id !='552':
            #print("plottable", id)
            fig, axs = plt.subplots(1, 1, figsize=(10, 10), subplot_kw={'projection': 'polar'}, layout='constrained')
            
            rf1 = [r for r in np.array(trimdf['rad'])] # *10
            r_trim = np.array(trimdf['rad'])
            axs.set_ylim(0, 300)

            
            axs.plot(np.array(trimdf['theta']), r_trim, alpha=0.3,c='dimgray')
            axs.scatter(np.array(trimdf['theta']), rf1, alpha=0.7,c='k') # fine  # theta # R2N
            axs.plot(np.array(usedf['theta']), np.array(usedf['rad']), alpha = 0.3, c='c')
            
            #axs.scatter(np.array(trim_chunk['TrimchunkTheta']), chunkdist, alpha=0.7, marker='$o$',s= 60, c= 'red') # 
            
            fakethetas3 = np.arange(0, 2*np.pi, 0.1)
            FakeR3 = np.full((len(fakethetas3)), 30)
            axs.plot(fakethetas3,FakeR3,'y')
            
            fakethetas29 = np.arange(0, 2.5*np.pi, 0.1)
            FakeR29 = np.full((len(fakethetas29)), 290)
            axs.plot(fakethetas29,FakeR29,'y')

            """#print(len(trim_chunk['TrimchunkTheta']), len(chunkdist))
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
            #plt.show()"""

        #for name, val in [('trimNG_circR', trimNG_circR)]:
        #    print(f"{name}: type={type(val)}, len={len(val) if hasattr(val, '__len__') else 'scalar'}")

        #print('trimNG_circR', trimNG_circR)
        outDict = {'Nest': nest, 'Condition': condition,'ID' : [id], 'StraightnessIndex' : [trim_StraightnessIDX], 'FrameHeadingsNoGaps2_CircR' : trimNG_circR, 'StraightnChunksCircR' : [trimChunkCIRCR], 'SpeedPerFrameNoGapsMeanT' : [trimMeanSpeeds],'SpeedPerFrameNoGapsMeanNG' : [trimf1_meanSpeed], 'FinalPointRel2Nest' : [trim_finalpointRel2Nest], 'FinalPoint': [trim_finalpoint_theta]}
        outdf_oneAnt = pd.DataFrame.from_dict(outDict)
        outdf = pd.concat([outdf, outdf_oneAnt], ignore_index=True)


    #outdf.to_csv(f"csv/StatsLikeCornelia{nest}_{condition}csv")
    # StatsLikeCorneliaNewNest_Unfamiliar ZV 3_MINUS1CutPathStartIndex
    outdf.to_excel(f"csv/StatsLikeCornelia{nest}_{condition}_290426.xlsx", index=False)
    #return outdf #outdf_Trim, outdf_TNG, trimchunkDict#, trimNGchunkDict # #outdf_FP, fpchunkDict
    return outdf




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
        #lastpoint = np.nan
    
    if max(rad) > smol:                        # first data point when ant crosses the 3cm boundry
        distsmoler3 = np.where(rad>smol)
        firstPoint = distsmoler3[0][0] #-1# 0
        
    else: # if the biggest val in rad is not bigger than smol, the path is only 3cm or less. keep the full path.
        firstPoint = np.nan #0 # N2 off route 1 594
    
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
    