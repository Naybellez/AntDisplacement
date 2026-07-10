import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from AT_plots import cart2pola, rel2Nest


def stats_condition(df, nest, condition, pplot=False, all=True):
    # This function will loop though all IDs of a nest and or condition
    # it then calculates path speed, straightness, distance travelled (between rows i & i-1 and total), 
    # these metrics are then plotted in box plots
    
    newdf = df[(df['Nest']==nest) & (df['Condition']== condition)] # 
    #print(newdf)
    unique_ids = np.unique(newdf['ID']) # get the unique IDs in a list

    # create empty df to add to
    outdf = pd.DataFrame({'A' : [np.nan]}) 
    outdf.dropna().empty
    outdf = outdf.drop('A', axis=1)

    # lists 
    ids = []
    
    # create lists to store one time metrics for later plotting
    straightpaths = [] # ?
    
    Straightness_Indexfp = []
    Straightness_IndexT = []
    
    StraightIndex_NoGap = []
    Straight_CircR_noGap = []
    StraightR2N_CircR_noGap = []

    straight_CircR_chunked = []

    #Straight_CircR_noGap2 = []
    #StraightR2N_CircR_noGap2 = []
    #straight_CircR_chunked2 = []
    #Straight_CircR_noGap_DEGREES = []
    #StraightR2N_CircR_noGapDEGREES = []
    #straight_CircR_chunkedDEGREES = []
    
    # HEADINGS
    finalhead29 = []
    finalhead29rel2Nest = []
    fp_finalHead = []
    fp_fHeadRel2Nest = []
    chunk_fHead = []
    chunk_fheadR2N = []

    dist_list_full = []
    # SPEED
    dist_list_trim = []
    speedPerFramemean_trim = []
    meanSpeed_FP = []
    speed_list_trim = []                              # """ ############# """

    dist_listNG = []
    speedPerFramemeanNG = []                          #""" ############# """
    speed_listNG = []
    beelinesfp = []
    beelinesT = []
    numframesT = []

    fullpathlen = []
    
    totalTime_fp = []
    totalTime_329 = []
    totalTime_329NoGaps = []
    totalTime_chunked = []

    fpNG_straightnessidx = []
    fpNG_meanspeed = []
    fpNG_numframes = []
    fpNG_disttrav = []
    fpNG_finalHead = []
    fpNG_totTime = []

    numframes329NG = []
    
    framesPerSec = 100# 100#1/100#25  # video recorded in 25 frames/ second
    #seconds = 1/ framesPerSec
    mm2cm = 10

    chosenOne = False
    
    checkStats2208 = []
    FP_circr = []
    fpChunkCircR = []

    for id in unique_ids:
        chosenIDS = [268, 289, 295, 296, 350, "268", "289", "295", "296", "350"]
        if nest == "Wigwam" and id in chosenIDS:
            chosenOne = True
        
        ids.append(id)
        # subset by ID - individual trial
        usedf = newdf[newdf['ID'] == id].copy()
        usedf = usedf.reset_index()
        #print(usedf)
        max_len=len(usedf)
        fullpathlen.append(max_len)
        
        fp_x = np.array(usedf['x']) # 
        fp_y =  np.array(usedf['y'])

        fp_theta, fp_rad = cart2pola(fp_x, fp_y)  # theta_all, rad
        fp_finalHead.append(fp_theta[-1])
        fp_fHeadRel2Nest.append(rel2Nest(fp_theta[-1]))

        usedf['fpdelta_distance(cm)'] = np.round(np.sqrt(usedf.loc[:,'x'].diff()**2 + usedf.loc[:,'y'].diff()**2),3)
        usedf['fpaccumdist'] = usedf['fpdelta_distance(cm)'].cumsum() 
        fp_dist = np.array(usedf['fpaccumdist'].dropna(axis=0))
        fpdeltadists = usedf['fpdelta_distance(cm)'].values
        #print(f" len of fp delta dists   {len(usedf['fpdelta_distance(cm)'])}   in array {len(fpdeltadists)}")
        usedf['fpspeed'] = np.round((fpdeltadists * framesPerSec), 3) #.dropna(axis=0)
        speeds = np.array(usedf['fpspeed'].dropna(axis=0))
        
        fpmeanSpeed = np.mean(speeds)
        meanSpeed_FP.append(fpmeanSpeed)
        fp_frames = usedf['frame'].values
        

        totalTime_fp.append(len(fp_frames)/framesPerSec)
        #print(usedf)

        FPdeltaDist=fpdeltadists[1:].cumsum()
        dist_list_full.append(FPdeltaDist[-1])

        ############################################## fp NG ###############################################
        """
        fpNG_straightnessidx
        fpNG_meanspeed
        fpNG_numframes
        fpNG_disttrav
        fpNG_finalHead
        fpNG_totTime
        """
        
        usedf['dI'] = usedf['frame'].diff(periods=1)
        fpf1 = usedf[usedf['dI']==1]
        # numframes
        fpNG_numframes.append(len(fpf1))
        # total time
        fpNG_totTime.append(len(fpf1)/framesPerSec)
        

        # distance travelled
        fpf1['delta_distance(mm)'] = np.round(np.sqrt(fpf1.loc[:,'x'].diff()**2 + fpf1.loc[:,'y'].diff()**2),3)
        fpf1['accumdist'] = fpf1['delta_distance(mm)'].cumsum()
        distances = fpf1['accumdist'].values
        fpNG_disttrav.append(distances[-1])
        # mean speed
        fpf1['speed(fps)'] = np.round(fpf1.loc[:,'delta_distance(mm)'].dropna(axis=0) * framesPerSec, 3) # / mm2cm)
        speeds = np.array(fpf1['speed(fps)'].dropna(axis=0))
        fpNG_meanspeed.append(np.mean(speeds))
        # straightness
        fpf1X = fpf1['x'].values
        fpf1Y = fpf1['y'].values
        fpf1_aracc = np.array(fpf1['accumdist'].dropna()) # np.unique() 
        fpf1_strIDX, fpf1beeline = np.round(StraightnessIndex(fpf1_aracc, fpf1X, fpf1Y), 3)
        fpNG_straightnessidx.append(fpf1_strIDX)
        # final heading
        fpf1Theta, fpf1Rad = cart2pola(fpf1X, fpf1Y)
        fpNG_finalHead.append(fpf1Theta[-1])


        

        # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS

        firstPoint, lastpoint = trimPath(fp_rad, 290, 30)
        print("[idx] firstPoint, lastpoint", firstPoint, lastpoint)
        
        if nest == "Wigwam" and condition == "On-route 1 ZV":
            print(f"PRE TRIM       ID:{id}  Nest:{nest}  Condition:{condition}  lenx:{len(fp_x)}    lenRADs:{len(fp_rad)}")
        
        trimedDF = usedf.truncate(firstPoint, lastpoint) #usedf[usedf['frame'].between(firstPoint, lastpoint)]
        print(f"[f#] Firset Point : {trimedDF['frame'].iloc(0)}  , Last Point : {trimedDF['frame'].iloc[-1]}")
        #print(trimedDF).append()
        trunkframeslen = len(trimedDF['frame'].values)
        totalTime_329.append(trunkframeslen / framesPerSec)
        
            
        if len(trimedDF) <=1:               # if there is little to no data for this ant between 3cm and 29 cm, drop and move on
            #print(id)
            
            Straightness_Index.append(np.nan)
            StraightIndex_NoGap.append(np.nan)
            
            Straight_CircR_noGap.append(np.nan)
            straight_CircR_chunked.append(np.nan)

            #Straight_CircR_noGap_DEGREES.append(np.nan)
            #StraightR2N_CircR_noGapDEGREES.append(np.nan)
            #straight_CircR_chunkedDEGREES.append(np.nan)
            
            speed_list_trim.append(np.nan)
            speedPerFramemean_trim.append(np.nan)
            speedPerFramemeanNG.append(np.nan)
            
            
            finalhead29.append(np.nan)
            finalhead29rel2Nest.append(np.nan)
            StraightR2N_CircR_noGap.append(np.nan)
            
            continue
            
        #trimedDF = trimedDF.copy()

        __x = np.array(trimedDF['x']) # x,y arrays from trimmed ds
        __y = np.array(trimedDF['y'])

        numframesT.append(len(trimedDF))
        # trimmed to 29cm final headings
        theta29, r29 = cart2pola(__x, __y)         # np.arctan2(y_, x_) # radians. converting to polar coordinates
        degrees29 = np.rad2deg(theta29)#theta29*180/np.pi 
        finalhead29.append(degrees29[-1])
        finalhead29rel2Nest.append(rel2Nest(degrees29[-1]))


        ###################### Keeping only data with no missing frames   f1  #####################
        trimedDF['dI'] = trimedDF['frame'].diff(periods=1) # difference in frame number (important bc ant may have been lost in tracking)
        trimmedDF_f1 = trimedDF[trimedDF['dI']==1] # continue only with continuous data - NO GAPS! Straightness index, not for speed calc
        #print(f"len of og {len(usedf)}  len trimmed {len(trimedDF)}  len f1 {len(trimmedDF_f1)}")

        x_ = np.array(trimmedDF_f1['x']) # x,y arrays from trimmed ds and no gaps!
        y_ = np.array(trimmedDF_f1['y'])

        dx_ = trimedDF['x'].diff(periods=1) # difference in x, y position
        dy_ = trimedDF['y'].diff(periods=1)

        thetaf1, rf1 = cart2pola(x_, y_)         # np.arctan2(y_, x_) # radians. converting to polar coordinates
        
        degrees = np.rad2deg(thetaf1) #theta*180/np.pi  # degrees
        degreesR2N = [rel2Nest(t) for t in degrees]
        thetaR2N = np.deg2rad(degreesR2N)

        framenum329NG = len(trimmedDF_f1['frame'].values)
        numframes329NG.append(framenum329NG)
        totalTime_329NoGaps.append(framenum329NG/framesPerSec)

        # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED

        ############################################    SPEED  TRIMMED PATH    ############################################
        trimedDF['delta_distance(mm)'] = np.round(np.sqrt(trimedDF.loc[:,'x'].diff()**2 + trimedDF.loc[:,'y'].diff()**2),3)# distance diff per frame  """ ######SpdList####### """
        trimedDF['speed(cm/s)'] = np.round(trimedDF.loc[:,'delta_distance(mm)'].dropna(axis=0) * framesPerSec, 3) # speed = dist / time """ ######SpdList####### """
        #speedPerFramemean = np.mean(trimedDF.loc[:,'delta_distance(mm)'] / framesPerSec) #""" ######speedPerFrameNG####### """
        speedPerFramemean = np.round(np.mean(np.array(trimedDF['speed(cm/s)'].dropna(axis=0))), 3)
        speedPerFramemean_trim.append(speedPerFramemean)
        
        ############################################## Different method for above ##############################################
        trimedDF['accumdist'] = trimedDF['delta_distance(mm)'].cumsum() #""" DOESM this give the same end num as adding up delta dist? """ 
        aracc = np.array(trimedDF['accumdist'].dropna(axis=0))# np.unique()
        total_dist_travelled = np.round(aracc[np.logical_not(np.isnan(aracc))][-1], 3) #.iloc[-1] # distlist here
        dist_list_trim.append(total_dist_travelled)
        trimedDF['dist_travelled'] = total_dist_travelled.item()

        total_frames = len(trimedDF['frame'])#.iloc[-1]

        totalSecs = (total_frames * framesPerSec)
        mean_speed = np.round(total_dist_travelled / totalSecs, 3)
        trimedDF['meanspeed_indiv_td/ts'] = mean_speed.item()
        speed_list_trim.append(mean_speed)     #""" ######SpdList####### """
        
        # MEDIAN SPEED for indiv
        m = np.array(trimedDF['speed(cm/s)'].dropna(axis=0))
        m = m[np.logical_not(np.isnan(m))]# """ #######SpdList###### """
        median_speed_indiv = np.median(m)
        trimedDF['medianspeed_indiv_cm/s'] = np.round(median_speed_indiv, 3)
        mean_pxs = np.mean(m)              #""" ######SpdList####### """
        trimedDF['meanspeed_indiv_cm/s'] = np.round(mean_pxs, 3)
        


        ############################################    SPEED  TRIMMED PATH  NO GAPS    ############################################
        #""" ######speedPerFrameNG####### """
        # is this worth calcing?
        trimmedDF_f1['delta_distance(mm)'] = np.round(np.sqrt(trimmedDF_f1.loc[:,'x'].diff()**2 + trimmedDF_f1.loc[:,'y'].diff()**2), 3)# distance diff per frame  """ ######SpdList####### """
        trimmedDF_f1['speed(cm/s)'] = np.round(trimmedDF_f1.loc[:,'delta_distance(mm)'].dropna(axis=0) * framesPerSec, 3) # speed = dist / time """  # / mm2cm)######SpdList####### """
        #speedPerFramemean = np.mean(trimedDF.loc[:,'delta_distance(mm)'] / framesPerSec) #""" ######speedPerFrameNG####### """
        speedPerFramemeanf1 =  np.round(np.mean(np.array(trimmedDF_f1['speed(cm/s)'].dropna(axis=0))), 3)
        speedPerFramemeanNG.append(speedPerFramemeanf1)#   
        
        ############################################## Different method for above ##############################################
        trimmedDF_f1['accumdist'] = trimmedDF_f1['delta_distance(mm)'].cumsum() #""" DOESM this give the same end num as adding up delta dist? """ 
        aracc = np.array(trimmedDF_f1['accumdist'].dropna(axis=0))# np.unique()
        total_dist_travelledf1 = np.round(aracc[np.logical_not(np.isnan(aracc))][-1], 3) #.iloc[-1]
        dist_listNG.append(total_dist_travelledf1)
        trimmedDF_f1['dist_travelled'] = total_dist_travelledf1.item()

        total_frames = len(trimmedDF_f1['frame'])#.iloc[-1]

        totalSecs = (total_frames * framesPerSec)
        mean_speed = np.round(total_dist_travelledf1 * totalSecs, 3)
        trimmedDF_f1['meanspeed_indiv_td/ts'] = np.round(mean_speed.item(), 3)
        speed_listNG.append(mean_speed)     #""" ######SpdList####### """
        
        # MEDIAN SPEED for indiv
        m = np.array(trimmedDF_f1['speed(cm/s)'].dropna(axis=0))
        m = m[np.logical_not(np.isnan(m))]# """ #######SpdList###### """
        
        median_speed_indiv = np.round(np.median(m), 3)
        trimmedDF_f1['medianspeed_indiv_cm/s'] = median_speed_indiv
        mean_pxs = np.mean(m)              #""" ######SpdList####### """
        trimmedDF_f1['meanspeed_indiv_cm/s'] = np.round(mean_pxs, 3)
        


        
        # Straightness_Index	StraightIndex_NoGap	Straight_CircR_noGap	StraightR2N_CircR_noGap	Straight_CircR_chunked
        # PATH STRAIGHTNESS  # PATH STRAIGHTNESS   # PATH STRAIGHTNESS   # PATH STRAIGHTNESS   # PATH STRAIGHTNESS   # PATH STRAIGHTNESS  
        
        ################################ Straightness Index   full path   (3-29cm)  ###############################
        araccT = np.array(trimedDF['accumdist'].dropna()) # np.unique() 
        araccfp = np.array(trimedDF['accumdist'].dropna())
        fullPath_straightnessIDX, beeline = np.round(StraightnessIndex(araccfp, __x, __y), 3)
        beelinesfp.append(beeline)
        fullPathT_straightnessIDX, beeline = np.round(StraightnessIndex(araccT, __x, __y), 3)
        beelinesT.append(beeline)
        Straightness_Indexfp.append(fullPath_straightnessIDX)
        Straightness_IndexT.append(fullPathT_straightnessIDX)#  aracc[np.logical_not(np.isnan(aracc))]
        trimedDF = trimedDF.assign(fullPath_straightnessIDX = fullPath_straightnessIDX)
        
        ############################ Straightness Index   No Gaps  (3-29cm)  ###############################
        trimmedDF_f1['delta_distance(mm)'] = np.round(np.sqrt(trimmedDF_f1.loc[:,'x'].diff()**2 + trimmedDF_f1.loc[:,'y'].diff()**2), 3)  #distance diff per frame
        trimmedDF_f1['accumdist'] = trimmedDF_f1['delta_distance(mm)'].cumsum()
        trimmed_dist = np.array(trimmedDF_f1['accumdist'].dropna(axis=0))

        araccf1 = np.unique(trimmed_dist)
        straightness_noGap, beelinef1 = np.round(StraightnessIndex(trimmed_dist, x_, y_), 3) #araccf1
        StraightIndex_NoGap.append(straightness_noGap)
        ################################ Circ_R Entire path #################################
        
        # put fp_theta intp circ_r.
        # Append to list
        FP_circr.append(new_circR(fp_theta))

        ################################ Circ_R from NO GAP headings  (3-29cm) #################################
        # circ_r_weighted
        # No Gap
        DEGREEF1 = np.rad2deg(thetaf1)
        
        Straight_CircR_noGap.append(np.round(new_circR(thetaf1),3))
        #Straight_CircR_noGap2.append(np.round(circ_r_weighted(thetaf1),3))
        #Straight_CircR_noGap_DEGREES.append(np.round(new_circR(DEGREEF1),3))
        
        # No Gap   Rel 2 Nest
        StraightR2N_CircR_noGap.append(np.round(new_circR(thetaR2N), 3))
        #StraightR2N_CircR_noGap2.append(np.round(circ_r_weighted(thetaR2N),3))
        #StraightR2N_CircR_noGapDEGREES.append(np.round(new_circR(degreesR2N),3))

        
        ######################### CHUNKING PATH in 2CM blocks. don't care about frame difference #########################
        # FROM FULL PATH
        fp_chunkedX, fp_chunkedY = get_chunkedPath(fp_dist, fp_x, fp_y)
        
        
        
        fp_newXdiff = np.diff(fp_chunkedX)  # fp_chunkedY
        fp_newYdiff = np.diff(fp_chunkedY)

        fp_chunkDir, fp_chunkDist = cart2pola(fp_chunkedX, fp_chunkedY)

        fp_chunkCircR = np.round(new_circR(fp_chunkDir))
        fpChunkCircR.append(fp_chunkCircR)
        
        # FROM TRIMED
        chunkedX, chunkedY = get_chunkedPath(trimmed_dist, x_, y_)
        newXdiff = np.diff(chunkedX)
        newYdiff = np.diff(chunkedY)

        ChunkDir, chunkdist = cart2pola(chunkedX, chunkedY)#
        chunklenframes = len(chunkedX)
        totalTime_chunked.append(chunklenframes/framesPerSec)
        
        if len(ChunkDir) >=1:
            chunk_fHead.append(ChunkDir[-1])
            chunk_fheadR2N.append(rel2Nest(ChunkDir[-1]))
        ChunkDirDEGREES = np.rad2deg(ChunkDir)
        ################################ Circ_R from CHUNKED headings  (3-29cm) #################################
        straightness_circr = np.round(new_circR(ChunkDir), 3)
        #straight_CircR_chunked2.append(np.round(circ_r_weighted(ChunkDir),3))
        #straight_CircR_chunkedDEGREES.append(np.round(new_circR(ChunkDirDEGREES),3))
        
        straight_CircR_chunked.append(straightness_circr)

        

        ########################################   Plot ALL IDs  if pplot  #############################################
        if pplot:
            fig, axs = plt.subplots(1, 1, figsize=(10, 10), subplot_kw={'projection': 'polar'}, layout='constrained')
            # ax.set_theta_zero_location("N")
            #axs.set_theta_zero_location("W")
            #axs.set_theta_direction(-1)
            chunkdist = [c for c in chunkdist] # *10
            rf1 = [r for r in rf1] # *10
            axs.plot(thetaf1, rf1, alpha=0.9,c='k') # fine  # theta # R2N
            axs.scatter(ChunkDir, chunkdist, alpha=0.7, marker='$o$',s= 60, c= 'red') # 
            axs.plot(ChunkDir, chunkdist, alpha=0.4,  c= 'red')
            
            
            fakethetas3 = np.arange(0, 2*np.pi, 0.1)
            #FakeR3 = np.full((len(fakethetas3)),np.sqrt(30**2 + 30**2)) # 
            FakeR3 = np.full((len(fakethetas3)), 30)
            axs.plot(fakethetas3,FakeR3,'y')
            
            fakethetas29 = np.arange(0, 2*np.pi, 0.1)
            #FakeR29 = np.full((len(fakethetas29)),np.sqrt(290**2 + 290**2))
            FakeR29 = np.full((len(fakethetas29)), 290)
            axs.plot(fakethetas29,FakeR29,'y')

            

            axs.quiver(ChunkDir[1:],  # x  
                chunkdist[1:],      # y
                newXdiff,    # U [0]
                newYdiff,
                alpha = 0.4,
                )
            #axs.grid(False)
            plt.title(f"{nest} {condition} {id}")
            #plt.savefig(f"{nest}_{condition}_{id}_PathAndChunked.jpg")
            plt.show()
        ########################################   Plot certain IDs   #############################################
        if id == '283' or id == '285' :
            trimmedDF_f1['frame']= trimmedDF_f1['frame'].astype('int32')
            fig, axs = plt.subplots(1, 1, figsize=(10, 10), subplot_kw={'projection': 'polar'}, layout='constrained')
            # ax.set_theta_zero_location("N")
            #axs.set_theta_zero_location("W")
            #axs.set_theta_direction(-1)
            axs.plot(thetaf1, rf1, alpha=0.9,c='k') # fine  # theta # R2N
            axs.scatter(ChunkDir, chunkdist, alpha=0.7, marker='$o$',s= 60, c= 'red') # 
            axs.plot(ChunkDir, chunkdist, alpha=0.4,  c= 'red')

            axs.quiver(ChunkDir[1:],  # x  
                chunkdist[1:],      # y
                newXdiff,    # U [0]
                newYdiff,
                alpha = 0.4,
                )
            #axs.grid(False)
            plt.title(f"{nest} {condition} {id}")
            #plt.savefig(f"{nest}_{condition}_{id}_PathAndChunked.jpg")
            plt.show()
            c = {"Nest": nest, "Condition": condition, "AntID": id, "chunked_heading": ChunkDir, "chunked_dist": chunkdist}
            dfc = pd.DataFrame.from_dict(c)
            columns = list(c.keys())
            
        # 220825 check the distance and beeline values for set ids - this could be where differences (C & N) originate
        checkids = ["286", "289", "295", "296", "350"]
        if str(id) in checkids:
            print(f"{id}")
            print(f"{id}   {nest}   {condition} 3-29cm allpath   beeline:{beeline}  totaldist:{total_dist_travelled}")
            print(f"{id}   {nest}   {condition} 3-29  dT=1       beeline {beelinef1}  totaldist:{total_dist_travelledf1}")
            checkStats2208.append([f"{id}   {nest}   {condition} 3-29cm allpath   beeline:{beeline}  totaldist:{total_dist_travelled}",
                                   f"{id}   {nest}   {condition} 3-29  dT=1       beeline {beelinef1}  totaldist:{total_dist_travelledf1}"])

        outdf = pd.concat([outdf, trimmedDF_f1]) # trimmedDF_f1  trimedDF
        outdf = outdf.dropna(axis=0, how='all')


    return outdf, straightpaths,ids,  Straightness_Indexfp, Straightness_IndexT, StraightIndex_NoGap, FP_circr, fpChunkCircR, Straight_CircR_noGap, StraightR2N_CircR_noGap, straight_CircR_chunked, meanSpeed_FP, speedPerFramemeanNG, speedPerFramemean_trim, dist_list_full, dist_list_trim, fp_finalHead, fp_fHeadRel2Nest,  finalhead29, finalhead29rel2Nest, chunk_fHead, chunk_fheadR2N, checkStats2208, beelinesfp,beelinesT, numframesT,numframes329NG, fullpathlen, totalTime_fp, totalTime_329, totalTime_329NoGaps, totalTime_chunked,fpNG_straightnessidx,fpNG_meanspeed,fpNG_numframes,fpNG_disttrav,fpNG_finalHead,fpNG_totTime



def chunk_path(x, y, chunk=5):
    out = []
    hold = []
    for idx, j in enumerate(x):
        if len(hold) <= chunk:
            hold.append((x[idx], y[idx]))
        if len(hold) == chunk or idx == len(x)-1:
            inter = hold.copy()
            out.append(inter)
            hold.clear()        
        idx+=1
    return out

def get_deltachunkdist(path):
    allchunkdist = 0
    #p = 0
    chunkdists = []
    hold = []
    #pp = []
    for chunk in path: # i want the total distance travelled in a chunk
        #print(f"len of chunk  {len(chunk)}")
        lc = len(chunk)
        for i in range(0, lc-1):
            cd = np.sqrt((chunk[i-1][0] -chunk[i][0])**2 + (chunk[i-1][1] - chunk[i][1])**2) # calc dist between chunk elements
            allchunkdist += cd
            #p +=cd
            hold.append(cd)
            if len(hold) == len(chunk)-1: # if chunk has 4 elements, hold will have 3 (2-1, 3-2, 4-3)
                k = hold.copy()
                chunkdists.append(sum(k))
                #pp.append(p)
                hold.clear()
    return allchunkdist, chunkdists#, pp


def get_straightchunks(x_, y_, chunkval):
    path = chunk_path(x_, y_, chunkval)
    bee = [((chunk[-1][0]- chunk[0][0])**2 + (chunk[-1][1] - chunk[0][1])**2)**0.5 for chunk in path]
    d, dist = get_deltachunkdist(path)
    straight = [bee[i]/dist[i] for i in range(len(dist))]
    heading_t, heading_r = cart2pola(x_, y_)
    
    return straight, (heading_t, heading_r)

"""path5 = chunk_path(x_, y_, 5)#  path chunk      
        #print(f"len p5 / number of chunks {len(path5)}")
        bee5 = [((chunk[-1][0]- chunk[0][0])**2 + (chunk[-1][1] - chunk[0][1])**2)**0.5 for chunk in path5] # beeline per chunk
        # distance travelled in chunks
        d5, dist5 = get_deltachunkdist(path5) # dist travelled er chunk
        straight5 = [bee5[i]/dist5[i] for i in range(len(dist5))]
        
        #print(f"straight5 : {straight5}")"""


def circ_r(theta):
    # custom function version of the matlab circ_r() as equivilant not found in python (scipy & Astro)
    # set parameter values based on matlab function, found in link below (Accessed 080825)
    # https://github.com/circstat/circstat-matlab/blob/master/circ_r.m
    #] ADAPTED WITH CHATgpt5
    #w = np.ones(len(alpha))
    theta = np.array(theta)
    c = np.mean(np.cos(theta))
    s = np.mean(np.sin(theta))
    return np.sqrt(c**2 + s**2)

def circ_r_weighted(theta, w=None, axis=None):
    theta = np.array(theta)

    if w is None:
        w = np.ones_like(theta)
    w = np.array(w)

    sum_w = np.sum(w, axis=axis)
    c= np.sum(w * np.cos(theta), axis=axis)/ sum_w
    s = np.sum(w * np.sin(theta), axis=axis) / sum_w
    return np.sqrt(c**2 + s**2)

def new_circR(alpha, w=None, d=0, dim=0):
    import math as maths
    """
    alpha : sample of angles in radians
    w : number of incidences if data binned. 
    d : spacing of bin centers 
    dim : compute along this dimension. we want the first non-zero element

    this function is not going to be used on binned data
    """
    # dim = 1
    if w is None:
        w = np.ones_like(alpha)
    w = np.array(w)
    #print(f"W :{w}")
    #print(f"1j  {1j}")
    # d = 0
    k = np.exp(1j*alpha) # Euler's formula
    #print(type(k), len(k), k)
    r = np.sum(np.multiply(w, k), dim) # weighted sum of cos & sin of angles. weights * e  across dim
    # obtain length
    r = np.single(abs(r)) / sum(w, dim) # normalise.  abs(r) = sqrt(c^2 + S^2)

    # if bin spacing - apply coorection factor to correct for bias in estimation of r
    if d != 0:
        c = d/2/np.sin(d/2)
        r = c*r

    return r

    
    

def trimPath(rad, big:int, smol:int):
    print(f"TRIM PATH ")
    #print(f"rad : {rad}")
    print(f"smol : {smol}   big : {big}")
    if max(rad) >= big:                      # last datapoint when ant crosses the 29cm boundry
        print(f"max rad > big")
        distBigger29 = np.where(rad>=big) # elements which are smaller than big # >
        print(f"distBigger29 shape {distBigger29}")
        lastpoint = distBigger29[0][0] # -10
        
    elif max(rad)<= big:
        print(f"max rad <= big")
        lastpoint = len(rad)
        #lastpoint = rad[-1]#len(rad)
    print(f"lp : {lastpoint}")
    
    if max(rad) >= smol:                        # first data point when ant crosses the 3cm boundry
        print(f"max rad >= smol")
        distsmoler3 = np.where(rad>=smol)
        firstPoint = distsmoler3[0][0] # 0
        
    else: # if the biggest val in rad is not bigger than smol, the path is only 3cm or less. keep the full path.
        print(f"fp = 0")
        firstPoint = 0
    print(f"fp {firstPoint}")
    
    return firstPoint, lastpoint


def get_chunkedPath(accumulatedDist:list, x, y, chunksize=20):
    oldr = 0
    start = 0
    dist_trav_chunk = 0
    chunkedPath2cm = []               # to contain (theta, r) at 2cm intervals
    numPoints = np.floor(accumulatedDist[-1]/chunksize) # how mancy chunks of 2cm
    newx = []
    newy = []
    #print(f" trimmed_dist{trimmed_dist}")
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


def turnCol2array(df, colname:str):
    return np.array(df[colname])


def StraightnessIndex(accumlativeDist, x, y):
    total_dist_travelled = accumlativeDist[np.logical_not(np.isnan(accumlativeDist))][-1]
    beeline = ((x[-1] - x[1])**2 + (y[-1] - y[1])**2)**0.5
    return beeline / total_dist_travelled, beeline
    