def stats_condition(df, nest, condition, all=True):
    # This function will loop though all IDs of a nest and or condition
    # it then calculates path speed, straightness, distance travelled (between rows i & i-1 and total), 
    # these metrics are then plotted in box plots
    
    newdf = df[(df['Nest']==nest) & (df['Condition']== condition)] # 
    
    straightpaths = []
    
    unique_ids = np.unique(newdf['ID']) # get the unique IDs in a list
    
    outdf = pd.DataFrame({'A' : [np.nan]}) # create empty df to add to
    outdf.dropna().empty
    # df = df.drop('column_name', axis=1)
    outdf = outdf.drop('A', axis=1)

    ids = []
    # create lists to store one time metrics for later plotting
    StraightnessIndex = []
    StraightIndex_NoGap = []
    Straight_CircR_noGap = []
    
    #straightIndex_chunked = []
    straight_CircR_chunked = []
    
    speed_list = []
    speedPerFrameNG = []
    dist_list = []

    beelines = []

    
    framesPerSec = 1/100#25  # video recorded in 25 frames/ second

    mm2cm = 10

    for id in unique_ids:
        ids.append(id)
        # subset by ID - individual trial
        usedf = newdf[newdf['ID'] == id].copy()
        #print(np.unique(usedf['Nest']), np.unique(usedf['Condition']), id)
        #if id == 556 or id == '556':
        #    print(usedf)
        max_len=len(usedf)
        #total_frames = usedf['frame'].iloc[-1]
        
        _x = np.array(usedf['x'])
        _y =  np.array(usedf['y'])

        theta_all, rad = cart2pola(_x, _y)
        
        # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS  # CUT PATHS
        if max(rad) >290:                      # last datapoint when ant crosses the 29cm boundry
            distBigger29 = np.where(rad>290)
            lastpoint = distBigger29[0][-1]
        else:
            lastpoint = len(rad)
        if max(rad)>30:                        # first data point when ant crosses the 3cm boundry
            distBigger20 = np.where(rad>30)
            firstPoint = distBigger20[0][0]
        else:
            firstPoint = 0

        #if id == 556 or id == '556':
        #    print("pre frame cut")
        #    print(trimedDF)
        trimedDF = usedf[usedf['frame'].between(firstPoint, lastpoint)]
        if len(trimedDF) <=1:               # if there is little to no data for this ant between 3cm and 29 cm, drop and move on
            print(id)
            StraightIndex_NoGap.append(np.nan)
            Straight_CircR_noGap.append(np.nan)
            straight_CircR_chunked.append(np.nan)
            speed_list.append(np.nan)
            speedPerFrameNG.append(np.nan)
            StraightnessIndex.append(np.nan)
            
            continue
        trimedDF = trimedDF.copy()
        trimedDF['dI'] = trimedDF['frame'].diff(periods=1) # difference in frame number (important bc ant may have been lost in tracking)
        trimmedDF_f1 = trimedDF[trimedDF['dI']==1] # continue only with continuous data - NO GAPS! Straightness index, not for speed calc

        x_ = np.array(trimmedDF_f1['x']) # x,y arrays from trimmed ds and no gaps!
        y_ = np.array(trimmedDF_f1['y'])

        dx_ = trimedDF['x'].diff(periods=1) # difference in x, y position
        dy_ = trimedDF['y'].diff(periods=1)


        theta, r = cart2pola(x_, y_)         # np.arctan2(y_, x_) # radians. converting to polar coordinates
        degrees = theta*180/np.pi  # degrees

        # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED # SPEED
        trimedDF['delta_distance(cm)'] = (np.sqrt(trimedDF.loc[:,'x'].diff()**2 + trimedDF.loc[:,'y'].diff()**2)/ mm2cm)# distance diff per frame
        trimedDF['speed(cm/s)'] = trimedDF.loc[:,'delta_distance(cm)']/ framesPerSec # speed = dist / time
        speedPerFrame = np.mean(trimedDF.loc[:,'delta_distance(cm)'] / framesPerSec)
        #print(f"spped per frame : {speedPerFrame}")
        speedPerFrameNG.append(speedPerFrame)
        
        
        trimedDF['accumdist'] = trimedDF['delta_distance(cm)'].cumsum()
        aracc = np.unique(np.array(trimedDF['accumdist']))
        total_dist_travelled = aracc[np.logical_not(np.isnan(aracc))][-1] #.iloc[-1]
        dist_list.append(total_dist_travelled)
        #trimmedDF_f1 = trimmedDF_f1.copy()
        trimedDF['dist_travelled'] = total_dist_travelled.item()

        total_frames = trimedDF['frame'].iloc[-1]

        totalSecs = (total_frames * framesPerSec)
        mean_speed = total_dist_travelled / totalSecs
        trimedDF['meanspeed_indiv_td/ts'] = mean_speed.item()
        
        # MEDIAN SPEED for indiv
        m = np.array(trimedDF['speed(cm/s)'])
        m = m[np.logical_not(np.isnan(m))]
        #print(m)
        median_speed_indiv = np.median(m)
        #print(f"median_speed_indiv   {median_speed_indiv}")
        trimedDF['medianspeed_indiv_cm/s'] = median_speed_indiv
        mean_pxs = np.mean(m)
        trimedDF['meanspeed_indiv_cm/s'] = mean_pxs
        speed_list.append(mean_speed)


        # PATH STRAIGHTNESS  # PATH STRAIGHTNESS   # PATH STRAIGHTNESS   # PATH STRAIGHTNESS   # PATH STRAIGHTNESS   # PATH STRAIGHTNESS  
        # path straightness ~ Straightness Index
        # full path
        aracc = np.unique(np.array(trimedDF['accumdist']))
        total_dist_travelled = aracc[np.logical_not(np.isnan(aracc))][-1]
        beeline =((_x[-1] - _x[1])**2 + (_y[-1] - _y[1])**2)**0.5
        beelines.append(beeline)
        straightness = beeline / total_dist_travelled
        StraightnessIndex.append(straightness) #  aracc[np.logical_not(np.isnan(aracc))]
        trimedDF = trimedDF.assign(straightness = straightness)#['straightness'] df = df.assign(industry='yyy') #StraightnessIndex[np.logical_not(np.isnan(StraightnessIndex))]#.item()
        """
        straight_list_full
        straight_list_noGap
        """
        
        # path straightness
        # No Gaps
        trimmedDF_f1['delta_distance(cm)'] =( np.sqrt(trimmedDF_f1.loc[:,'x'].diff()**2 + trimmedDF_f1.loc[:,'y'].diff()**2) / mm2cm)# distance diff per frame
        trimmedDF_f1['accumdist'] = trimmedDF_f1['delta_distance(cm)'].cumsum()
        trimmed_dist = np.array(trimmedDF_f1['accumdist'])
        
        araccf1 = np.unique(np.array(trimmedDF_f1['accumdist']))
        total_dist_travelledf1 = araccf1[np.logical_not(np.isnan(araccf1))][-1]
        beeline_noGap =((x_[-1] - x_[1])**2 + (y_[-1] - y_[1])**2)**0.5
        straightness_noGap = beeline_noGap / total_dist_travelledf1
        StraightIndex_NoGap.append(straightness_noGap)
        # trimmedDF_f1['straightness'] = StraightIndex_NoGap.item()
        trimmedDF_f1 = trimmedDF_f1.assign(straightnessNG = straightness_noGap)

        # Circ_R from No Gaps headings
        Straight_CircR_noGap.append(circ_r(theta))

        # Chunking path in 2CM blocks. don't care about frame difference
        chunk = 2
        #print("len of r" ,len(r))
        #print("len of x_" ,len(x_))
        oldr = 0
        start = 0
        dist_trav_chunk = 0
        chunkedPath2cm = []               # to contain (theta, r) at 2cm intervals
        numPoints = np.floor(trimmed_dist[-1]/20) # how mancy chunks of 2cm
        #print(f"numPoints  {numPoints}")
        newx = []
        newy = []
        #print(f" trimmed_dist{trimmed_dist}")
        for idx,p in enumerate(trimmed_dist[1:]):  # 1. what we are iterating through    2. start index
            if oldr == 0:
                oldr = p                   # get the first radius position
            # find next point 2cm away

            if abs(abs(p) - abs(oldr)) >= chunk:          # if the difference between the current position and the last logged pos is greater or equal to 2cm (20 radians)/ our chunk size
                newx.append(x_[idx])
                newy.append(y_[idx])
                #chunkedPath2cm.append((theta[idx],p))
                oldr = p
                dist_trav_chunk += (p-oldr)
                #start == idx
            idx +=1
        
        newx = np.array(newx)
        newy = np.array(newy)

        newdir, newdist = cart2pola(newx, newy)
        #print(f"newx  {newx[:5]}        newy   {newy[:5]} ")
        diffnewx = np.diff(newx)
        diffnewy = np.diff(newy)
        #print(f" diffnewx  {diffnewx} diffnewy   {diffnewy}" )
        ChunkDir, chunkdist = cart2pola(diffnewx, diffnewy)


        #print(f" ChunkDir {ChunkDir} chunkdist {chunkdist}")
        #print(f"checking indexing  all : {chunkedPath2cm[:5]}     only 2nd el: {[c[0] for c in chunkedPath2cm[:5]]}")
        #print(id, "chunkedPath2cm", chunkedPath2cm)
        #chunked_thetas = [c[0] for c in chunkedPath2cm]#chunkedPath2cm[:][0]
        #chunked_rs = [r[1] for r in chunkedPath2cm]
        straightness_circr = circ_r(ChunkDir)
        #print(id, "chunked_thetas", chunked_thetas)
        #print(id, "straightness_circr", straightness_circr)
        #print(f"straightness circ_r of chunked thetas   {straightness_circr}")
        straight_CircR_chunked.append(straightness_circr)
        """
        straightIndex_chunked
        straight_CircR_chunked
        """

        if id == '283' or id == '285' :
            trimmedDF_f1['frame']= trimmedDF_f1['frame'].astype('int32')
            fig, axs = plt.subplots(1, 1, figsize=(10, 10), subplot_kw={'projection': 'polar'}, layout='constrained')
            
            axs.plot(theta, r, alpha=0.9,c='k') # fine
            axs.scatter(newdir, newdist, alpha=0.7, marker='$o$',s= 60, c= 'red') # 
            axs.plot(newdir, newdist, alpha=0.4,  c= 'red')

            axs.quiver(newdir[1:],  # x
                newdist[1:],      # y
                diffnewx,    # U [0]
                diffnewy,
                alpha = 0.4,
                )
            #axs.grid(False)
            plt.title(f"{nest} {condition} {id}")
            plt.savefig(f"{nest}_{condition}_{id}_PathAndChunked.jpg")
            plt.show()
            c = {"Nest": nest, "Condition": condition, "AntID": id, "chunked_heading": ChunkDir, "chunked_dist": chunkdist}
            dfc = pd.DataFrame.from_dict(c)
            columns = list(c.keys())
            with open("ChunkedHeadings_283_285"+'.csv', "a+", newline="") as f:
                # using dictwriter
                writer = csv.DictWriter(f, fieldnames=columns)
                # using writeheader function
                if f.tell() == 0:
                    writer.writeheader()
                writer.writerow(c)
                f.close()
            
            

        if all:
            print("last heading",usedf['y'].iloc[-1])
            print("angle in radians:  ", theta[-1])
            print("angle in degrees:  ", degrees[-1])

            
            trimmedDF_f1 = trimmedDF_f1.replace(np.nan,0)
            plt.scatter(x=trimmedDF_f1['frame'][2:], y=trimmedDF_f1['accumdist'][2:],c=trimmedDF_f1['frame'][2:], alpha=0.4,vmin=0, vmax=max_len+200, cmap="gist_rainbow")
            
            plt.title(f"Distance travelled {id}.  Average speed: {mean_speed}")
            plt.show()


        outdf = pd.concat([outdf, trimmedDF_f1])
        outdf = outdf.dropna(axis=0, how='all')

    
    

    
    plt.boxplot(StraightnessIndex)
    plt.title(f"straightnessIDX for {nest} {condition}")
    plt.show()


    plt.boxplot(StraightIndex_NoGap)
    plt.title(f"straightnessIDX NoGaps for {nest} {condition}")
    plt.show()
    
    plt.boxplot(Straight_CircR_noGap)
    plt.title(f"straightness Circ_r for {nest} {condition}")
    plt.show()

    plt.boxplot(speed_list)
    plt.title(f"Speed ave for {nest} {condition}")
    plt.show()

    #plt.boxplot(dist_list)
    #plt.title(f"distance travelled for {nest} {condition}")
    #plt.show()

    return outdf, straightpaths,ids,  StraightnessIndex, StraightIndex_NoGap, Straight_CircR_noGap, straight_CircR_chunked, speed_list, speedPerFrameNG, dist_list, beelines

        