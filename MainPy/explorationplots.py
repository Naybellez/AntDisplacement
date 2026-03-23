# place to put functions while still working them out
# This mainly concerns heading direction calcuations

# Imports
import matplotlib.pyplot as plt
import numpy as np
import scipy
import astropy.stats as astro
import math as maths
from AT_plots import cart2pola, rel2Nest

def get_circmean(headingslist, specify=""):
        mean_heading = scipy.stats.circmean(headingslist)#np.mean(final_headings_list_theta) #np.radians(polar_offset(np.mean(final_headings_list))) 
        print(f" mean heading  {specify} : {mean_heading}")
        return mean_heading

def cut_path(r_full, x, y, endcut=290, startcut=20):
    # Cornelia - path cutting  between 2 and 29 cm
    if max(r_full) >endcut:
        distBigger29 = np.where(r_full>endcut) # getting all points the path is further than 29cm from the center of the board
        lastpoint = distBigger29[0][-1] # getting the last time this happens (final heading)
        #print(f"last point {lastpoint}")
    else:
        lastpoint = len(r_full) # if the ant never makes it to 29cm from center, take the last pos of the ant
        
    if max(r_full)>startcut:
        distBigger20 = np.where(r_full>startcut) # same as above but getting the the point the ant passes 2cm from the center 
        firstPoint = distBigger20[0][0] # taking the first point this happens
    else:
        firstPoint = 0

    x_cut = x[firstPoint: lastpoint] # using the above indices to cut the path between 2cm and 29cm
    y_cut = y[firstPoint: lastpoint]
    return x_cut, y_cut

def add_plot_arrows(ax, nestdeg=180, *args:tuple):
    # takes in axes to plot on; direction of nest (in degrees); any number of additional arrows - must be in a tuple of (angle, "colour")
    # adds a red arrow in direction of nest
    # adds
    nestDir = np.radians(180) # Nest is at 0 # polar_offset(0)
    y_val = 290
    aro_w = 2
    shrink_val = 0
    alpha_val = 0.5
    ax.annotate('Nest', xy=(nestDir, y_val), xytext=(nestDir,y_val), arrowprops=dict(facecolor="red", shrink=shrink_val, width=aro_w)) # arrow to check working of arrow
    # arrow pointing to the mean of cut paths DARK BLUE
    for idx, arg in enumerate(args):
        ax.annotate(f"{arg[2]}", xy=(arg[0], y_val), xytext=(arg[0], y_val), arrowprops=dict(facecolor=arg[1], shrink=shrink_val, alpha=alpha_val,width=aro_w))
    

def delta_pos(usedf,_x, _y, xname='x', yname='y'):
    r = np.sqrt(_x**2, _y**2)
    usedf['dx'] = usedf[xname].diff(periods=1) # periods = 1, take current row from following row
    usedf['dy'] = usedf[yname].diff(periods=1)
    return usedf, r

def headingdir_seyi(usedf, offset):
    headingdirs=[]
    for idx, row in usedf.iterrows():
        #print(row)
        if row['dx'] is not None:
            if row['dx'] ==0 and row['dy'] == 0:
                heading = np.nan
                headingdirs.append(heading)
            elif row['dx'] == 0 and row['dy'] > 0:
                heading = 0
                headingdirs.append(heading)
            elif row['dx'] == 0 and row['dy'] < 0:
                heading = 180
                headingdirs.append(heading)
            elif row['dx'] < 0 and row['dy'] == 0:
                heading = 270
                headingdirs.append(heading)
            elif row['dx'] > 0 and row['dy'] == 0:
                heading = 90    
                headingdirs.append(heading)
            else:
                angle = np.rad2deg(np.arctan2(row['dy'], row['dx']))
                headingdirs.append((offset-angle)) #% 360#180 is the offset, 360 scales between 0 & 360 degrees
    return headingdirs


def rayleigh_circmean(final_headings_list_theta):
    # Cornelia - calc circ mean if path is directed
    # rayleigh distribution - observed when overall magnitude is related to direction
    """ Takes in a list of theta heading directions in radians
        Outputs a circular mean IF rayleigh test score below 0.05"""
    rayleigh_ans = astro.rayleightest(np.array(final_headings_list_theta))
    # calc the mean of all final heading directions    
    print("rayleigh directedness res ", type(rayleigh_ans))
    if rayleigh_ans <= 0.05:
        circmean_heading_theta = get_circmean(final_headings_list_theta)
        print(f"circ mean heading theta {circmean_heading_theta}")
    else:
        circmean_heading_theta = None
    return circmean_heading_theta


def seyiheading_from_d(dy, dx, offset=90):
    if dx ==0 and dy == 0:
        heading = np.nan
    elif dx == 0 and dy > 0:
        heading = 0
    elif dx == 0 and dy < 0:
        heading = 180
    elif dx < 0 and dy == 0:
        heading = 270
    elif dx > 0 and dy == 0:
        heading = 90    
    else:
        angle = np.rad2deg(np.arctan2(dy, dx))
        #need to use modulus % to scale things back to 0 to 360 degrees
        heading = (offset-angle)% 360 #
    return heading




# functionalising and working out best offset
def heading_workingout_multi(df, nest, condition, all=True, seyiornay=False, offset=(False, 180), arrows=-1, offsettype=1):
    # 240425 - using scipy circular stats functions
    # sample df by nest and condition type
    """ Produces polar plot of multiple ant paths per condition.
         Final Heading is highlighted in blue O and beige arrows
         Paths plotted in grey
         x num of triangles drawn to show strategic points such as nest direction
         """
    newdf = df[(df['Nest']==nest) & (df['Condition']== condition)] # 
    unique_ids = np.unique(newdf['ID']) # get the unique IDs in a list
    if offset[0]:
        offsetval = offset[1]
    else:
        offsetval = 0
    
    """ BEGIN """
    for id in unique_ids:
        # subset df further by trial/ ant ID
        usedf = newdf[newdf['ID'] == id].copy()
        headingcalcvariations(usedf, offsetval, arrows, figtitle=f'{nest}  {condition} offset{offset[0]} offsetype{offsettype}')


def find_nanlst(list):
    for idx, i in enumerate(list):
        if maths.isnan(i):
            print(idx, i)

def headingcalcvariations(usedf, offsetval, arrows=-1, indexname:str='frame', figtitle='',xname='x', yname='y', ylim=(400, 900)):
    # split to not include id looping.
    # lists to hold final headings (radians or degrees)
    final_headings_list_theta = []    
    final_r_list_theta = []
    # 'setting' vars for plotting
    alphaval_path = 0.15
    alpha_finalp = 0.7
    arrow_frames = arrows
    step = 10
    
    # set fig size
    fig = plt.figure(figsize=(30, 30)) #10, 10
    ax1 = fig.add_subplot(331,projection='polar') #451
    ax9 = fig.add_subplot(332,projection='polar') #459
    ax17 = fig.add_subplot(333,projection='polar') 

    #ax20 = fig.add_subplot(4,5,20,projection='polar') 
    
    _x = np.array(usedf[xname]) # getting out our cartesian coordinates from the df
    _y =  np.array(usedf[yname])



    # adds delta pos to df
    usedf, r_full_nayog = delta_pos(usedf,_x,_y, xname, yname) # change in x, y pos added to df
    #if seyiornay== True:
    theta_full_seyi = headingdir_seyi(usedf, offsetval) # Seyi function
    #theta_full_seyi = [0 if maths.isnan(i) else i for i in theta_full_seyi] 
    #find_nanlst(theta_full_seyi)
    
    #else:
    theta_full_nay, r_full_nay = cart2pola(_x,_y) # Nay function
    theta_d, r = cart2pola(usedf['dx'], usedf['dy'])

    # Cornelia - path cutting  between 2 and 29 cm
    x_cut_cornelia, y_cut_cornelia = cut_path(r_full_nay, _x, _y)
    dx_cut_cornelia, dy_cut_cornelia = cut_path(r_full_nay, usedf['dx'], usedf['dy'])
    theta_cornelia, r_cornelia = cart2pola(x_cut_cornelia, y_cut_cornelia) # transform to pola coordinates
    dtheta_cornelia, dr_cornelia = cart2pola(dx_cut_cornelia, dy_cut_cornelia)
    #theta_cornelia = [0 if maths.isnan(i) else i for i in theta_cornelia]
    finalpoint_theta = theta_cornelia[-1] # taking the final point in RADIANS

    headings_end_rel2nest_cornelia = [rel2Nest(a) for a in np.rad2deg(dtheta_cornelia)]

    #find_nanlst(headings_end_rel2nest_cornelia)
    headings_end_offsetminus_seyi = [d + offsetval for d in theta_full_seyi]#[(offsetval- a) 
    #find_nanlst(headings_end_offsetminus_seyi)

    
    #print("24")
    # Nay No Offset#
    cut = len(r_full_nay)
    if len(usedf[indexname]) > cut:
        corn_index = usedf[indexname][:cut]
    else:
        corn_index = usedf[indexname]
    print("n theta diff", len(theta_d))
    print("thetafullnay", theta_full_nay[:10])
    
    ax1.quiver(theta_full_nay[::arrow_frames],  # x
              r_full_nay[::arrow_frames],      # y
              usedf['dy'][::arrow_frames],
              usedf['dx'][::arrow_frames],
              #np.sin(theta_d[::arrow_frames]),    # U
              #np.cos(theta_d[::arrow_frames]),  # V #r_full_nay
              usedf[indexname][::arrow_frames],   # C
              ec='k', cmap="inferno", alpha=0.4)# headings_end[:] headings_end[:]
    ax1.scatter(theta_full_nay[:], r_full_nay[:],  c=corn_index, cmap="gist_rainbow", s=0.7, alpha=alphaval_path)
    ax1.title.set_text('nay no offset')
    ax1.set_ylim(ylim[0],ylim[1])

     # Seyi  # offset minus
    
    
    plttheta_seyi = [np.deg2rad(k + offsetval) for k in theta_full_seyi]
    print("theta_full_seyi",theta_full_seyi[:10], np.deg2rad(theta_full_seyi[:10]))
    
    ax9.quiver(theta_full_nay[::arrow_frames],#plttheta_seyi[::arrow_frames],
        r_full_nay[::arrow_frames],      # y
        plttheta_seyi[::arrow_frames],#usedf['dy'][::arrow_frames],
        plttheta_seyi[::arrow_frames],#usedf['dx'][::arrow_frames],
        #np.sin(np.deg2rad(plttheta_seyi[::arrow_frames])),    # U
        #np.cos(np.deg2rad(plttheta_seyi[::arrow_frames])),  # V
        
        usedf[indexname][::arrow_frames],   # C
        ec='k', cmap="inferno", alpha=0.4)# headings_end[:] headings_end[:]
    ax9.scatter(theta_full_nay[:], r_full_nay[:],  c=corn_index, cmap="gist_rainbow", s=0.7, alpha=alphaval_path)
    ax9.title.set_text('seyi offset minus')
    ax9.set_ylim(ylim[0],ylim[1])
   
    # Cornelia  rel2nest
    print("corn rel",len(headings_end_rel2nest_cornelia))
    print("corn r",len(r_cornelia))
    print(len(usedf[indexname]))
    cut = len(r_cornelia)
    if len(usedf[indexname]) > cut:
        corn_index = usedf[indexname][:cut]
    else:
        corn_index = usedf[indexname]
    #print("V",np.cos(np.deg2rad(r_cornelia[arrow_frames:])))
    #print("C",usedf[indexname][arrow_frames:])  # C
    """
    theta_cornelia
    r_cornelia
    dtheta_cornelia
    dr_cornelia
    """
    print("headings_end_rel2nest_cornelia", np.deg2rad(headings_end_rel2nest_cornelia)[:10])
    ax17.quiver(theta_full_nay[::arrow_frames],
        r_full_nay[::arrow_frames],      # y
        np.deg2rad(headings_end_rel2nest_cornelia)[::arrow_frames],#dy_cut_cornelia[::arrow_frames],#usedf['dy'][::arrow_frames],
        dx_cut_cornelia[::arrow_frames],#usedf['dx'][::arrow_frames]#np.deg2rad(headings_end_rel2nest_cornelia)[::arrow_frames],#dx_cut_cornelia[::arrow_frames],#usedf['dx'][::arrow_frames],
        #np.sin(np.deg2rad(headings_end_rel2nest_cornelia[::arrow_frames])),    # U
        #np.cos(np.deg2rad(headings_end_rel2nest_cornelia[::arrow_frames])),  # V
        corn_index[::arrow_frames],   # C
        ec='k', cmap="inferno", alpha=0.4)# headings_end[:] headings_end[:]
    ax17.scatter(theta_full_nay,
                 r_full_nay[:],
                 c=corn_index, cmap="gist_rainbow", s=0.7, alpha=alphaval_path)
    ax17.title.set_text('cornelia rel2nest')
    ax17.set_ylim(ylim[0],ylim[1])


    final_headings_list_theta.append(finalpoint_theta) 
    final_r_list_theta.append(r_cornelia[-1] ) # append to final radius lis
    find_nanlst(final_headings_list_theta)
    find_nanlst(final_r_list_theta)

    # For all ants in this condition
    circmean_heading_theta = rayleigh_circmean(final_headings_list_theta)
    # taking the standard deviation of the final headings list
    mean_std_theta = scipy.stats.circstd(final_headings_list_theta)#np.std(final_headings_list_theta)
    print(f" circ mean std  theta {mean_std_theta}")
    print(f" stats nums {circmean_heading_theta}{final_headings_list_theta}{mean_std_theta}")
    # Blue O final heading direction
    
    ax1.scatter(final_headings_list_theta, final_r_list_theta, alpha=alpha_finalp, marker='$o$',s= 60) # plot the final heading directions

    ax9.scatter(final_headings_list_theta, final_r_list_theta, alpha=alpha_finalp, marker='$o$',s= 60) 

    ax17.scatter(final_headings_list_theta, final_r_list_theta, alpha=alpha_finalp, marker='$o$',s= 60)

    
    print(f"final_headings_list_theta, final_r_list_theta {final_headings_list_theta}{final_r_list_theta}")
    
    fig.suptitle(figtitle)
    if circmean_heading_theta is not None:
        add_plot_arrows(ax1,(final_r_list_theta, 'blue', "fin theta"),(circmean_heading_theta, 'green', "CircMean"),(mean_std_theta, 'orange', "CircSTD"))
    else:
        add_plot_arrows(ax1,(final_r_list_theta, 'blue', "fin theta"), (mean_std_theta, 'orange', "CircSTD"))

    #ax.grid(False)
    plt.xticks([]) 
    plt.yticks([])
    plt.show()
    
        