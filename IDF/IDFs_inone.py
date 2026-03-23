import os
import os.path


import numpy as np
import matplotlib.pyplot as plt

from matplotlib.lines import Line2D
from datetime import datetime, date, timedelta

import mpl_toolkits.mplot3d
from mpl_toolkits.mplot3d import Axes3D 
from matplotlib.gridspec import GridSpec

import cv2
import PIL 
from PIL import Image, ImageChops

import pickle

def IDF_handler(image_path, save_path = "C:/Users/frogl/pythoncode/lecunBackUp/SAves/", seasons=True, entries=11, hasData=False):

    # have specific folder for these specific sets of data
    # count files in folder  --- num
    # if data, file =  save_path+"rIDF_Seasons" + num -1 + ".pkl"
    # otherwise, file = above plus 1
    file = save_path+"rIDF_Seasons.pkl"
    if hasData == True:        
        print('TRUE')
        if os.path.exists(save_path):
            with open(file, "rb") as f:
                loc_roll_diffs, loc_names = pickle.load(f)
                print(len(loc_names))#, loc_names[0])
                #print("IDF handler. loc_names", loc_names)
    
    
    else:
        images_by_loc = sort_imagesby_loc(image_path)
        #print(len(images_by_loc), images_by_loc[:][0])
        loc_names = [i[0] for i in images_by_loc]
        sorted_by_datetime = sort_by_datetime(images_by_loc)
        loc_roll_diffs = get_roll_diffs(sorted_by_datetime, image_path) #
        # time is in loc_roll_diffs[:][2][2]
        #print("IDF handler. loc_names", loc_names)
        if not os.path.exists(save_path):
            os.makedir(save_path)
        with open(file, "wb") as f:
            pickle.dump([loc_roll_diffs, loc_names], f)

    #print("IDF handler. loc_names", loc_names)
    #print(len(loc_roll_diffs))
    # [location[0], startdate, example_outs]
    multiplot(loc_roll_diffs,loc_names=loc_names, seasons=seasons, entries= entries)


def IDF_Blankhandler(image_path, seasons=True, entries=11):
    images_by_loc = sort_imagesby_loc(image_path)
    loc_names = [i[0] for i in images_by_loc]
    #print("IDF blank handler. loc_names", loc_names)

    Blankmultiplot(loc_names,loc_names=loc_names, seasons=seasons, entries= entries)


def Blankmultiplot(chosen_figs,loc_names, w_space=0.01, h_space=0.2, condition = "", entries=11, seasons=True): #  w_space=-0.45, h_space=0.01,
    cols = ['2D', '3D']
    rows = ['Location']
    blank = cv2.imread("C:/Users/frogl/LecunBackup_repo/AntvisBackup/Assets/WhiteBlank.jpg")
    rownum = int(np.ceil(entries / 2))
    wrap_num = entries - rownum

    f, axarr = plt.subplots(rownum, 4, figsize=(23, 23), gridspec_kw = {'wspace':w_space, 'hspace':h_space, 'width_ratios':[1, 1, 1, 1]},subplot_kw={'projection': '3d'}) # , constrained_layout=True

    """
    colvar1 = 0
    colvar2 = 2#3
    
    for location in range(len(chosen_figs)):
        row = location
        if row > rownum-1:
            row -= rownum
            colvar1 = 1#3
            colvar2 = 4#6
        for col in range(colvar1, colvar2):
            
            if col == 0 or col == 2:
    
    """
    colvar1 = 0
    colvar2 = 3#3
    print(f"len chosen figs {len(chosen_figs)}")
    for location in range(len(chosen_figs)):
        row = location
        if row > rownum-1:
            row -= rownum
            colvar1 = 3 #1
            colvar2 = 6 #4
        for col in range(colvar1, colvar2):
            if col == 0 and row == 5:
                plt.imshow(blank)
                #plt.show()
            if col == 0 or col == 2: #1 4
                continue
            elif col == 1 or col == 3: # 2 5
                continue
            else:
                continue

    # Add Row Labels
    for row in range(rownum):
        #if row == 5 and 
        loc_left = loc_names[row]
        print(f"location name {loc_left}")
        #print("Blank Multiplot. row in range row labels. loc left", loc_left)
        if loc_left.upper() =='l6'.upper():
            print(f"loc 6 has been activated!")
            continue
        else:
            axarr[row, 0].text2D(0.0001, 0.5, s=loc_left.upper(), transform=axarr[row, 0].transAxes,
                           rotation=0, va='center', ha='right', fontsize=18, fontweight='bold', alpha=0.9)
        
        loc_right = loc_names[row + wrap_num]
        axarr[row, 2].text2D(0.0001, 0.5, s=loc_right.upper(), transform=axarr[row, 2].transAxes,
                           rotation=0, va='center', ha='right', fontsize=18, fontweight='bold', alpha=0.9)
        
        
    f.lines.append(Line2D([0.5, 0.5], [0.15, 0.85], # Line to visually split multiplot into 2
                        transform=f.transFigure,
                        color='lightgray', lw=5, clip_on=False))
    
    axarr[0,0].set_title(cols[0], fontsize=15, pad=1, fontweight='bold') # 5#, color ='#008000')
    axarr[0,1].set_title(cols[1], fontsize=15, pad=1, fontweight='bold') # 5#, color= '#CC79A7')
    axarr[0,2].set_title(cols[0], fontsize=15, pad=1, fontweight='bold') # 5#, color ='#008000')
    axarr[0,3].set_title(cols[1], fontsize=15, pad=1, fontweight='bold') # 5#, color= '#CC79A7')

    

    plt.suptitle(f"Rotational Image Differences (rIDF) For each Location in the IDSW Dataset \n {condition}", fontsize=22) #y=1.01, 

    plt.show()

    ########################################################################################
    #######################################################################################
    ##################################################################################

def multiplot(chosen_figs,loc_names, w_space=0.2, h_space=0.3, condition = "", entries=11, seasons=True): #  w_space=-0.45, h_space=0.01,
    cols = ['2D', '3D']
    rows = ['Location']
    # time is in chosen_figs[k][2][2]

    
    rownum = int(np.ceil(entries / 2))
    wrap_num = entries - rownum

    fig = plt.figure(figsize=(20,20)) #
    #h_ratios = [[0.6, 1, 0.6, 1],[0.6, 1, 0.6, 1],[0.6, 1, 0.6, 1],[0.6, 1, 0.6, 1],[0.6, 1, 0.6, 1]] , height_ratios=h_ratios
    gs = fig.add_gridspec(rownum, 4, wspace=w_space, hspace=h_space, width_ratios=[0.5, 1, 0.5, 1]) #[0.5, 1, 0.5, 1]
    # https://matplotlib.org/2.1.1/tutorials/intermediate/gridspec.html
    # above link to subplot exact positioning tutorial/ documentaiton
    # leftest plots need to move right a bit to see legends
    

    axarr = np.empty((rownum, 4), dtype = object) #
    
    for i in range(rownum): #
        for j in range(4): #
            if i == 5 and j == 2:
                continue
            if j in [0, 2]: # Alternating
                axarr[i, j] = fig.add_subplot(gs[i, j]) # 2D
                pos = axarr[i, j].get_position()
                if j == 0:
                    axarr[i, j].set_position([pos.x0 +0.04, pos.y0, pos.width, pos.height-0.003])
                else:
                    axarr[i, j].set_position([pos.x0 +0.04, pos.y0, pos.width, pos.height-0.003])

            else:
                axarr[i, j] = fig.add_subplot(gs[i,j], projection = '3d') #
                pos = axarr[i, j].get_position()
                axarr[i, j].set_position([pos.x0, pos.y0, pos.width, pos.height])#+0.02


    #print('len chosen figs',len(chosen_figs))
    #                          x           y
    fig.lines.append(Line2D([0.49, 0.49], [0.15, 0.85], # Line to visually split multiplot into 2
                    transform=fig.transFigure,
                    color='lightgray', lw=3, clip_on=False))
    

    colvar1 = 0
    colvar2 = 2#3
    locationNames = []
    for location in range(len(chosen_figs)): 
        print(f"location: {chosen_figs[location][0]}")
        locationNames.append(chosen_figs[location][0])
        #print(f"loc 2 {chosen_figs[location][2]}")
        row = location
        if row > rownum-1:
            row -= rownum
            colvar1 = 1#3
            colvar2 = 4#6
        for col in range(colvar1, colvar2):
            
            if col == 0 or col == 2:
                # 2D version of plot
                f = threeD_imageDiffPlot_forMulti(chosen_figs[location][2],axarr[row, col], start_date = chosen_figs[location][1], locname = chosen_figs[location][0] ,rotate_axis = True, seasons=seasons) # 2D
                
            elif col == 1 or col == 3:
                # 3D verion of plot
                f = threeD_imageDiffPlot_forMulti(chosen_figs[location][2],axarr[row, col], start_date = chosen_figs[location][1], locname = chosen_figs[location][0], seasons=seasons) # 3D
            else:
                continue

    
    for row in range(rownum):
        print(f"loc names {locationNames}")

        loc_left = locationNames[row]
        loc_right = locationNames[row + wrap_num]

        """if rotate_axis == False:
        axarr[row, 0].text2D(0.001, 0.5, s=loc_left.upper(), transform=axarr[row, 0].transAxes,
                           rotation=0, va='center', ha='left', fontsize=18, fontweight='bold')
        
        
        axarr[row, 2].text2D(0.001, 0.5, s=loc_right.upper(), transform=axarr[row, 2].transAxes,
                           rotation=0, va='center', ha='left', fontsize=18, fontweight='bold')
        else:"""
        axarr[row, 0].text(-0.6, 0.5, s=loc_left.upper(), transform=axarr[row, 0].transAxes,
                           rotation=0, va='center', ha='left', fontsize=18, fontweight='bold')
        
        
        axarr[row, 2].text(-0.6, 0.5, s=loc_right.upper(), transform=axarr[row, 2].transAxes,
                           rotation=0, va='center', ha='left', fontsize=18, fontweight='bold')
        
        
    for i in range(rownum):
        for j in [0, 2]:
            axarr[i, j].set_frame_on(False)
            #axarr[i, j].set_yticks([])
            #axarr[i, j].set_xticks([])
            #axarr[i, j].set_zticks([])
            axarr[i, j].patch.set_alpha(0.0)
            axarr[i, j].patch.set_color('white')

    c_map = {"spring": '#50c878',
                     "summer" : '#ffa501',
                     "autumn" : '#640d5f',
                     "winter" : '#4782bb'}
    
    c_map2 = {'morning' : '#40e0d0',
             'afternoon': '#9400d3',
             'evening': '#0a3052'}
    if seasons:
        legend_elements = [Line2D([0], [0], color= c_map['spring'], label='spring', lw=6),
                          Line2D([0], [0], color = c_map['summer'], label='summer', lw=6),
                          Line2D([0], [0], color= c_map['autumn'], label='autumn', lw=6),
                          Line2D([0], [0], color = c_map['winter'], label='winter', lw=6)]
    else:
        legend_elements = [Line2D([0], [0], color= c_map2['morning'], label='morning', lw=6),
                          Line2D([0], [0], color = c_map2['afternoon'], label='afteroon', lw=6),
                          Line2D([0], [0], color= c_map2['evening'], label='evening', lw=6)]
    
    
    axarr[0,0].set_title(cols[0], fontsize=15, pad=1, fontweight='bold') # 5#, color ='#008000')
    axarr[0,1].set_title(cols[1], fontsize=15, pad=1, fontweight='bold') # 5#, color= '#CC79A7')
    axarr[0,2].set_title(cols[0], fontsize=15, pad=1, fontweight='bold') # 5#, color ='#008000')
    axarr[0,3].set_title(cols[1], fontsize=15, pad=1, fontweight='bold') # 5#, color= '#CC79A7')

    plt.suptitle(f"Rotational Image Differences (rIDF) For each Location in the IDSW Dataset \n {condition}", y=0.94,fontsize=22) #y=1.01, 
    #plt.colorbar()
    #                                                                      x, y, width, height
    fig.legend(handles=legend_elements, loc ='upper center', bbox_to_anchor=(0.5, 0.91), fontsize='large')
    if seasons:
        plt.savefig(f"Multi_rIDF_SEASONS_{condition}.png", dpi=500, bbox_inches="tight")
    else:
        plt.savefig(f"Multi_rIDF_DAYTME_{condition}.png", dpi=500, bbox_inches="tight")
    #plt.show()

def threeD_imageDiffPlot_forMulti(example_outs,ax1, rotate_axis=False, elv=0, azm=0, count_cent=1, locname ="", save_loc = '/its/home/nn268/antvis/antvis/optics/Captains_Log/IDF/rIDF/Multi/Unwrapped/', start_date="", seasons=True):
    #fig= plt.figure(figsize=(10, 8), constrained_layout=True)
    #gs = GridSpec(1, 1,figure=ax)#  width_ratios=[8, 1], wspace=0.1, 
    
    #ax1 = ax.add_subplot(gs[0], projection='3d')
    
    rolls = np.arange(-226, 226, 1)
    
    
    if rotate_axis == False: # 3D
        ax1.set_xlabel('Rotation', fontweight='bold')
        ax1.set_zlabel('r IDF', fontweight='bold', rotation='vertical')
        ax1.set_ylabel('Time (days)', fontweight='bold')
        
    else: # 2D
        ax1.set_xlabel('Time (days)', fontweight='bold')
        #ax1.set_xticks([])
        ax1.set_ylabel('min r IDF', fontweight='bold', rotation='vertical')
        #ax1.xaxis.set_visible(False)
    #ax1.set_zlabel('Image Difference')
    
    # side wise, print every x 10
    
    #width = 452
    mins = []
    dates = []
    #times = []
    count = 0
    
    ## [location[0], startdate, example_outs]
    for idx, dateresults in enumerate(example_outs):
        #print(dateresults)

        #print("len example outs: ",len(example_outs))
        #print("len dateresults: ",len(dateresults))
        #print('date results [0]',dateresults[0])
        #print('date results [1]',dateresults[1])
        dates.append(dateresults[0])
        #times.append(dateresults[][])
        count +=1
        #print(dates)
        ridf_vals = []
        for resulttuple in dateresults[1]:
            #[name, rotations, time]
            ridf_vals.append(resulttuple[1]) # rotations

        c_map = {"spring": '#50c878',
                     "summer" : '#ffa501',
                     "autumn" : '#640d5f',
                     "winter" : '#4782bb'}
        
        c_map2 = {'morning' : '#40e0d0',
                 'afternoon': '#9400d3',
                 'evening': '#0a3052'}

        #print(f"ridf_vals  : {ridf_vals}")
        #print("")
        #print(f"rolls {rolls}")
        #print("")
        #print(f"dateresults[0]]*len(ridf_vals) {dateresults[0]*len(ridf_vals)}")
        mins.append(min(ridf_vals))
        #print(f"min ridf vals {min(ridf_vals)}")
        if seasons:
            if count%count_cent == 0 :
                season = get_equinox(start_date + timedelta(days = dateresults[0]))
                if rotate_axis == False:
                    ax1.plot(rolls, [dateresults[0]]*len(ridf_vals), ridf_vals, color=c_map[season], label=season, alpha=0.1) # , norm(result) #  [0]*width
                else:
                    #ax1.plot([dateresults[0]], min(ridf_vals), color=c_map[season], label=season) # 2D # *len(ridf_vals)
                    ax1.scatter([dateresults[0]], min(ridf_vals), color=c_map[season], label=season)
        else:
            if count%count_cent == 0 :
                MoA = get_MA(dateresults[2])
                if rotate_axis == False:
                    ax1.plot(rolls, [dateresults[0]]*len(ridf_vals), ridf_vals, color=c_map2[MoA], label=MoA,  alpha=0.1)
                else:#                x            y           
                    #ax1.plot([dateresults[0]], min(ridf_vals), color=c_map2[MoA], label=MoA) # 2D # *len(ridf_vals)
                    ax1.scatter([dateresults[0]], min(ridf_vals), color=c_map2[MoA], label=MoA)
                #ax1.set_box_aspect((1, 1, 0.5))
        #mins.append(min(ridf_vals))
    
    #if rotate_axis == True:
    #    ax1.view_init(elev = elv, azim=azm)
    
    
    #          x                   y                          z
    if rotate_axis == False:
        ax1.plot([0]*len(mins), dates, mins, color = 'navy')
    if rotate_axis:
        ax1.plot(dates, mins, color = 'navy')
        addition = 'rotate'+'e'+str(elv)+'azim'+str(azm)
    else:
        addition = '3d'
    #plt.savefig(save_loc+f"rIDF_{locname}_{addition}_forMulti.jpg", dpi=500, pad_inches=0)
    #plt.show()
#return fig

def find_savepath(name, type):
    types = ['rIDF', 'tIDF']
    if type not in types:
        print(f'{type} not recognised path')
        return 'IDF/UknownPlots/'
        
    if name == '001':
        return f'IDF/{type}/L1/'
    elif name == '002':
        return f'IDF/{type}/L2/'
    elif name == '003':
        return f'IDF/{type}/L3/'
    elif name == '004':
        return f'IDF/{type}/L4/'
    if name == '005':
        return f'IDF/{type}/L5/'
    if name == '006':
        return f'IDF/{type}/L6/'
    if name == '007':
        return f'IDF/{type}/L7/'
    if name == '008':
        return f'IDF/{type}/L8/'
    if name == '009':
        return f'IDF/{type}/L9/'
    if name == '010':
        return f'IDF/{type}/L10/'
    if name == '011':
        return f'IDF/{type}/L11/'
        

def sort_imagesby_loc(image_path):
    l1 = []
    l2 = []
    l3 = []
    l4 = []
    l5 = []
    l6 = []
    l7 = []
    l8 = []
    l9 = []
    l10 = []
    l11 = []
    
    for image in os.listdir(image_path):
        if image [4:7] == '001':
            l1.append(image)
        elif image [4:7] == '002':
            l2.append(image)
        elif image [4:7] == '003':
            l3.append(image)
        elif image [4:7] == '004':
            l4.append(image)
        elif image [4:7] == '005':
            l5.append(image)
        elif image [4:7] == '006':
            l6.append(image)
        elif image [4:7] == '007':
            l7.append(image)
        elif image [4:7] == '008':
            l8.append(image)
        elif image [4:7] == '009':
            l9.append(image)
        elif image [4:7] == '010':
            l10.append(image)
        elif image [4:7] == '011':
            l11.append(image)
        else:
            print(image)
    return [['l1', l1], ['l2', l2],['l3', l3],['l4', l4],['l5', l5],['l6', l6], ['l7', l7],['l8', l8],['l9', l9],['l10', l10],['l11', l11]]

def sort_by_datetime(images_by_loc):
    # sorts the locations images by the date and time information within the file path
    date_sorted = []
    for location in images_by_loc:
        sorted_location = sorted(location[1], key=lambda x:datetime.strptime(
            x.split('_')[1] + x.split('_')[2], "%d%m%y%H%M"))
        date_sorted.append([location[0], sorted_location])#
    return date_sorted

def get_equinox(input_date):
    #print(len(date))
    #print(date)
    year = str(input_date.year)[2:4]
    year = int(year)
    #print("in equinox    ",year)
    #print(f"2003{year}")
    spring_start = f"0103{year}"#meteorological  # f"2003{year}"#equinox
    summer_start = f"0106{year}"#meteorological  # f"2106{year}"#solstice
    autumn_start = f"0109{year}"#meteorological  # f"2209{year}"#equinox
    winter_start = f"0112{year}"#meteorological  # f"2112{year}"#solstice
    
    spring = datetime.strptime(spring_start, '%d%m%y') #sun.march_equinox(year)
    summer = datetime.strptime(summer_start, '%d%m%y')#sun.june_solstice(year)
    autumn = datetime.strptime(autumn_start, '%d%m%y')#sun.september_equinox(year)
    winter = datetime.strptime(winter_start, '%d%m%y')#sun.sun.december_solstice(year)

    if spring <= input_date < summer:
        return 'spring'
    elif summer <= input_date < autumn:
        return 'summer'
    elif autumn <= input_date < winter:
        return 'autumn'
    else:
        return 'winter'

def get_MA(input_date):
    time = input_date
    time = int(time)
    morning = '0800'
    afternoon = '1200'
    evening = '1700'

    if morning <= input_date < afternoon:
        return 'morning'
    elif afternoon <= input_date < evening:
        return 'afternoon'
    else:
        return 'evening'

def get_roll_diffs(sorted_by_datetime, image_path):
    # handles getting the pixel differences per 1 degree roll
        roll_differences = []
        for location in sorted_by_datetime:
            #print('location:',location[0][0])
            if len(location[1]) <=0:
                continue
            example_outs, _, startdate = get_rollDifferences(location[1], type='rIDF', image_path = image_path)
            roll_differences.append([location[0], startdate, example_outs[1:]])
        return roll_differences


def get_rollDifferences(SortedLocation, type, image_path):
    # calculates the total pixel difference between image A and image B
    # image B is image A with yaw axis roll applied
    # output is a list where each element is a nested list of location name and all rotational difference information
    # the rotational difference information is another nested list of the axis roll applied and the summated pixel differce for that roll value

    # array of yaw rotations to loop through. image width is 452, 452/2 = 226. -226 max left, +226 max right
    rolls = np.arange(-226, 226, 1)
    # list to hold the Name (from file name), rotation results (calculated below), image capture time (from file name)
    example_outs = []
    # reading in the first image of the sorted by location images
    img = cv2.imread(image_path + SortedLocation[0])
    # number of seconds in a day, this is to know how long had passed between the first image (reference image) capture and the comparison image
    secondsperday = 86400
    # extract the date from the file name
    start_date = SortedLocation[0][8:19].split('_')
    print(f"The first picture was taken at {start_date}")
    # add time to the data varible 
    start_date = start_date[0]+ start_date[1]
    start_date = datetime.strptime(start_date, '%d%m%y%H%M')

    # reference image to PIL format for later calcuations 
    img1 = Image.fromarray(img)
    
    years = []
    times_taken = []
    for image in SortedLocation[1:]:
        name = (image[8:19]).split('_') 
        loc = image[4:7] # location from file name
        time = name[1] # get time element
        save_path = find_savepath(loc, type) # chooses correct subfolder based on location
        if not os.path.exists(save_path):
                os.makedirs(save_path)
        date = datetime.strptime(name[0], '%d%m%y') # date into date format
        
        times_taken.append(time)
        years.append(date)
        # calc time difference
        name = (datetime.strptime(name[0] + name[1], '%d%m%y%H%M') - start_date).total_seconds() / secondsperday
        rotations = [] # holds IDF results for each rotation
        
        img = cv2.imread(image_path + image)
        img2 = Image.fromarray(img)
    
        # yaw rotate img 2
        for roll in rolls:
            rolled_img2 = np.roll(img2, roll, axis=1) #yaw rotates image roll amount (1 pixel column)
            rolled_img2 = Image.fromarray(rolled_img2)
            diff = ImageChops.difference(img1, rolled_img2) # calculate the pixel differences
            
            diff.save(save_path+f"_{name}_{roll}_{image}") 
            
            diff_sum = np.array(diff).sum() # summated difference for this yaw roll

            rotations.append([roll, diff_sum])
        example_outs.append([name, rotations, time])

    example_outs_results =[]

    for i in example_outs[1][1]:
        example_outs_results.append(i[1]) # location name
    return example_outs, example_outs_results, start_date


