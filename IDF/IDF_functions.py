import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from datetime import datetime, date, timedelta

import mpl_toolkits.mplot3d
from mpl_toolkits.mplot3d import Axes3D 
from matplotlib.gridspec import GridSpec

import numpy as np
import cv2
import PIL 
from PIL import Image, ImageChops
import os

# to colour group the plots by season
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
    #print(len(date))
    #print('input_date',input_date)
    time = input_date
    time = int(time)
    morning = '0800'
    afternoon = '1200'
    evening = '1700'

    
    #morning = datetime.strptime(morning_start, '%H%M')
    #afternoon = datetime.strptime(afternoon_start, '%H%M')
    #evening = datetime.strptime(evening_start, '%H%M')
    

    if morning <= input_date < afternoon:
        return 'morning'
    elif afternoon <= input_date < evening:
        return 'afternoon'
    else:
        return 'evening'
        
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

def get_rollDifferences(SortedLocation, type, image_path):
    print(SortedLocation)#[0])#[4:7])
    diff_list = []
    
    rolls = np.arange(-226, 226, 1)
    example_outs = []
    img = cv2.imread(image_path + SortedLocation[0])
    secondsperday = 86400
    
    # x.split('_')[1] + x.split('_')[2], "%d%m%y%H%M"))
    start_date = SortedLocation[0][8:19].split('_')
    timeofday = start_date[1]
    print(f"The first picture was taken at {start_date}")
    start_date = start_date[0]+ start_date[1]
    start_date = datetime.strptime(start_date, '%d%m%y%H%M')#.date()
    #print(start_date)
    
    img1 = Image.fromarray(img)
    
    years = []
    times_taken = []
    
    for image in SortedLocation[1:]:
        name = (image[8:19]).split('_') 
        loc = image[4:7]
        save_path = find_savepath(loc, type)
        if not os.path.exists(save_path):
            os.makedirs(save_path)

        date = datetime.strptime(name[0], '%d%m%y')
        time = name[1]
        years.append(date)
        times_taken.append(time)
        #get_equinox(date)
        #print(date)
        name = (datetime.strptime(name[0] + name[1], '%d%m%y%H%M') - start_date).total_seconds() / secondsperday#+"_"+image[15:19]
        rotations = []
        
        img = cv2.imread(image_path + image)
        #print(img.shape)
        img2 = Image.fromarray(img)
    
        # yaw rotate img 2
        for roll in rolls:
            rolled_img2 = np.roll(img2, roll, axis=1)
            rolled_img2 = Image.fromarray(rolled_img2)
            diff = ImageChops.difference(img1, rolled_img2)
            diff.save(save_path+f"_{name}_{roll}_{image}") #+f"_{idx}_{i}"

            diff_sum = np.array(diff).sum()

            rotations.append([roll, diff_sum])
        example_outs.append([name, rotations, time])

    example_outs_results =[]

    for i in example_outs[1][1]:
        example_outs_results.append(i[1])
    return example_outs, example_outs_results, start_date




# for single plot (includes title and legend)
def threeD_imageDiffPlot(example_outs, rotate_axis=False, elv=0, azm=0, count_cent=1, locname ="", seasons = True):
    fig = plt.figure(figsize=(10, 8), constrained_layout=False)
    gs = GridSpec(1, 2, width_ratios=[8, 1], wspace=0.1, figure=fig)
    
    ax1 = fig.add_subplot(gs[0], projection='3d')
    
    ax1.set_ylabel('Time since first data collection (days)')
    if rotate_axis == False:
        ax1.set_xlabel('Rotation')
    else:
         ax1.set_xlabel('')
        
    ax1.set_zlabel('Image Difference')
    
    width = 452 
    mins = []
    dates = []
    count = 0
    
    for dateresults in example_outs:
        
        dates.append(dateresults[0])
        count +=1
        #print(dates)
        ridf_vals = []
        for resulttuple in dateresults[1]:
            ridf_vals.append(resulttuple[1])

        #print("date results ",dateresults)
        #print("date results [0] ",dateresults[0])
        
        if seasons == True:
            c_map = {"spring": '#50c878',
                     "summer" : '#ffa501',
                     "autumn" : '#ff7f00',
                     "winter" : '#4782bb'}
            if count%count_cent == 0 :
                season = get_equinox(start_date + timedelta(days = dateresults[0]))
            
        else:
            c_map = {'morning' : '#40e0d0',
                    'afternoon': '#9400d3',
                    'evening': '#0a3052'}
            if count%count_cent == 0 :
                season = get_equinox(start_date + timedelta(days = dateresults[2]))
            
            ax1.plot(rolls, [dateresults[0]]*len(ridf_vals), ridf_vals, color=c_map[season], label=season) # , norm(result) #  [0]*width

        mins.append(min(ridf_vals))
    
    if rotate_axis == True:
        ax1.view_init(elev = elv, azim=azm)

    #          x                   y                          z
    ax1.plot([0]*len(mins), dates, mins, color = 'r')

    legend_handles = [
    Line2D([0], [0], color=color, lw=3, label=season.capitalize())
    for season, color in c_map.items()]
        
    legend_ax = fig.add_subplot(gs[1])
    legend_ax.axis('off')

    legend_ax.legend(handles=legend_handles, loc= 'center')

    plt.subplots_adjust(left=0.07, right=0.99, top=0.9999999, bottom=0.000000001)

    plt.suptitle(f"Rotational Image Difference (rIDF) over time for Location {locname}")#, loc='left')
    plt.show()



# For Multiplot (no titles no legend)
def threeD_imageDiffPlot_forMulti(example_outs, rotate_axis=False, elv=0, azm=0, count_cent=1, locname ="", save_loc = '/its/home/nn268/antvis/antvis/optics/Captains_Log/IDF/rIDF/Multi/Unwrapped/', start_date="", seasons=True):
    fig= plt.figure(figsize=(10, 8), constrained_layout=True)
    gs = GridSpec(1, 1,figure=fig)#  width_ratios=[8, 1], wspace=0.1, 
    
    ax1 = fig.add_subplot(gs[0], projection='3d')
    
    rolls = np.arange(-226, 226, 1)
    
    ax1.set_ylabel('Time since first data collection (days)')
    if rotate_axis == False:
        ax1.set_xlabel('Rotation')
    else:
         ax1.set_xlabel('')
        
    ax1.set_zlabel('Image Difference')
    
    # side wise, print every x 10
    
    width = 452
    mins = []
    dates = []
    times = []
    count = 0
    
    
    for dateresults in example_outs[1:]:
        
        dates.append(dateresults[0])
        times.append(dateresults[2])
        count +=1
        #print(dates)
        ridf_vals = []
        for resulttuple in dateresults[1]:
            ridf_vals.append(resulttuple[1])

        c_map = {"spring": '#50c878',
                     "summer" : '#ffa501',
                     "autumn" : '#ff7f00',
                     "winter" : '#4782bb'}
        
        """if count%count_cent == 0 :
            season = get_equinox(start_date + timedelta(days = dateresults[0]))
            
            ax1.plot(rolls, [dateresults[0]]*len(ridf_vals), ridf_vals, color=c_map[season], label=season) # , norm(result) #  [0]*width"""
        
        c_map2 = {'morning' : '#40e0d0',
                 'afternoon': '#9400d3',
                 'evening': '#0a3052'}
        
        if seasons:
            if count%count_cent == 0 :
                season = get_equinox(start_date + timedelta(days = dateresults[0]))
                
                ax1.plot(rolls, [dateresults[0]]*len(ridf_vals), ridf_vals, color=c_map[season], label=season) # , norm(result) #  [0]*width
        else:
            if count%count_cent == 0 :
                MoA = get_MA(dateresults[2])
                ax1.plot(rolls, [dateresults[0]]*len(ridf_vals), ridf_vals, color=c_map2[MoA], label=MoA)
                # example_outs.append([name, rotations, time])
        mins.append(min(ridf_vals))
    
    if rotate_axis == True:
        ax1.view_init(elev = elv, azim=azm)
    
    
    #          x                   y                          z
    ax1.plot([0]*len(mins), dates, mins, color = 'r')
    if rotate_axis:
        addition = 'rotate'+'e'+str(elv)+'azim'+str(azm)
    else:
        addition = '3d'
    plt.savefig(save_loc+f"rIDF_{locname}_{addition}_forMulti.jpg", dpi=500, bbox_inches='tight',pad_inches=0)
    plt.show()


    