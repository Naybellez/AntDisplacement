# Track anbalysis like functions madfe by Nay
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def centerOnLoc(dataframe, xname='x', yname='y', outxname='new_x', outyname='new_y', foodcenter=(795, 707)):
    # Use this after Seyi's find_points in trajectory_process_functions, to get food loc pos
    # This function adds two columns to df for new x, y coords made relative to foodcenter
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

def cart2pola(_x, _y):
    # converts x, y coords into polar coords
    r = np.sqrt(_x**2 + _y**2)  # radius
    theta = np.arctan2(_y, _x)  # angle in radians # actan2
    return  theta, r


def create_polar_plot(df_coordinates, max_len, title:str, pindex='frame', save =False, xname='x', yname='y', bkgrnd=None, step =10, foodcentered =False):
    from trajectory_process_functions import heading_from_d
    """takes in a pandas df
    max_len is the max length of all df to be plotted. used to visually see the time taken- time from frames
    convert data from df series to np.array for plotting
    This function creates a cartesian and a polar plot.
    cartesian plots ontop of image if bkgrnd is provided. 
    Step controlls frequency of heading direction arrows.
    """
    
    _x = np.array(df_coordinates[xname])
    _y =  np.array(df_coordinates[yname])
    dx_ = df_coordinates[xname].diff(periods=1)
    dy_ = df_coordinates[yname].diff(periods=1)
    seyi_head_deg =[] 
    for (dx, dy) in zip(dx_, dy_):
        seyi_head_deg.append(seyiheading_from_d(dx,
                                   dy,
                                   offset=90))
    seyi_head_degp90 = [d+90 for d in seyi_head_deg]
    seyi_head_rad = np.deg2rad(seyi_head_degp90)

    # before polar conversion, need to set data relative to food at center.
    # get food pos
    # Convert to polar coordinates
    if foodcentered:
        newx = np.array(df_coordinates['new_x'])
        newy = np.array(df_coordinates['new_y'])
        theta, r = cart2pola(newx, newy)
    else:
        theta, r = cart2pola(_x, _y)
    corn_head_deg = []
    for t in theta:
        corn_head_deg.append(rel2Nest(t, offset=90))
    corn_head_rad = np.deg2rad(corn_head_deg)

    fig = plt.figure(figsize=(10, 10)) #10, 10
    ax1 = fig.add_subplot(221)
    ax2 = fig.add_subplot(222,projection='polar')

    
    if bkgrnd is not None:
        implot = ax1.imshow(bkgrnd)
    scatter1 = ax1.scatter(_x, _y, alpha=0.4,s= 2, c=df_coordinates[pindex], vmin=0, vmax=max_len, cmap="gist_rainbow") #gist_rainbow
    ax1.grid(False)
    
    
    # Plot the points
    scatter2 = ax2.scatter(theta, r, alpha=0.4, s= 2,c=df_coordinates[pindex], vmin=0, vmax=max_len, cmap="gist_rainbow") #nipy_spectral
    
    ax1.quiver(_x[::step],  # x
        _y[::step],      # y
        np.sin(seyi_head_rad[::step]),    # U [0]
        np.cos(seyi_head_rad[::step]),  # V
        df_coordinates[pindex][::step],   # C
        ec='k', cmap="gist_rainbow")# Seyi
    

    # quivers for polar plot
    ax2.quiver(theta[::step],  # x
        r[::step],      # y
        dy_[::step],    # U [0]
        dx_[::step],  # V
        df_coordinates[pindex][::step],   # C
        ec='k', cmap="ocean")# headings_end[:] headings_end[:]
    ax2.set_ylim(min(r),max(r)+10)

    # plot final pos
    ax1.scatter(_x[-1], _y[-1], alpha=0.4, marker='$o$',s= 60, c= 'blue') 
    ax2.scatter(theta[-1], r[-1], alpha=0.4, marker='$o$',s= 60, c= 'blue') 
    # start point pos
    ax1.scatter(_x[0], _y[0], alpha=0.4, marker='$o$',s= 60, c= 'red') 
    ax2.scatter(theta[0], r[0], alpha=0.4, marker='$o$',s= 60, c= 'red') 
    
    legend2 = fig.legend(*scatter2.legend_elements(),
                    loc="upper right", title="frames")
    fig.add_artist(legend2)
    fig.suptitle(title)
    if save == True:
        plt.savefig(title)        
    
    plt.show()

# non plot stats functions

def get_circmean(headingslist, specify=""):
    """takes in a list of heading directions """
    mean_heading = scipy.stats.circmean(headingslist)
    print(f" mean heading  {specify} : {mean_heading}")
    return mean_heading

def speedDistStats(df, xname="x", yname="x", frameName ="frame", framesPerSec=100):
    """creates lists for speed, distance travelled, and straightness of path per frame
    adds columns to df copy """
    usedf = df.copy()
    dist_list = []
    speed_list = []
    straight_list = []
    
    _x = np.array(usedf[xname])
    _y =  np.array(usedf[yname])
    
    num_frames = usedf[frameName].iloc[-1] - usedf[frameName].iloc[0]
    total_time_s = num_frames/framesPerSec
    total_frames = usedf[frameName].iloc[-1]
    
    theta, r = cart2pola(_x, _y)
    degrees = theta*180/np.pi  # convert to degrees
    
    usedf['delta_distance(pix)'] = np.sqrt(usedf.loc[:,xname].diff()**2 + usedf.loc[:,yname].diff()**2) # distance diff per frame
    usedf['speed(px/s)'] = usedf.loc[:,'delta_distance(pix)'] / framesPerSec # speed = dist / time
    usedf['accumdist'] = usedf.loc[:,'delta_distance(pix)'].cumsum() # add the delta distances. last calc = total distance
    total_dist_travelled = usedf['accumdist'].iloc[-1]
                       
    Average_speed = total_dist_travelled / (total_frames * framesPerSec) # take total distance and divide by total time taken #
    usedf['Av_speed'] = Average_speed
    
    dist_list.append(total_dist_travelled)
    speed_list.append(Average_speed)

    beeline =((_x[-1] - _x[1])**2 + (_y[-1] - _y[1])**2)**0.5
    straightness = beeline / total_dist_travelled
    straight_list.append(straightness)
    usedf['striaghtness'] = straightness
    return dist_list, speed_list, straight_list, usedf



