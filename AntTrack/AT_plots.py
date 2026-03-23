import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


def cart2pola(_x, _y):
    _x = np.array(_x)
    _y = np.array(_y)
    
    r = np.sqrt(_x**2 + _y**2)  # radius
    theta = np.arctan2(_y, _x)  # angle in radians # actan2
    #print(f"len theta {len(theta)}")
    return  theta, r

def rel2Nest(polar_pos, offset=180):
    if polar_pos >=0:
        polar_pos_rel2Nest = offset - polar_pos # relative to nest dir
    else:
        polar_pos_rel2Nest = (-offset) - polar_pos
    return polar_pos_rel2Nest

def get_angle(posR, posT):
    #print("get angle")
    #print(posR)
    #print(posT)
    # returns angle
    xr, yr = posR
    xt, yt = posT
    return np.arctan((yt-yr)/(xt-xr))
    

def create_polar_plot(df_coordinates, max_len, title:str, pindex='frame', save =False, xname='x', yname='y', bkgrnd=None, step =10, foodcentered =False):
    from explorationplots import seyiheading_from_d
    # takes in a pandas df
    # max_len is the max length of all df to be plotted. used to visually see the time taken- time from frames
    # convert data from df series to np.array for plotting
    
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
        -np.cos(seyi_head_rad[::step]),  # V
        df_coordinates[pindex][::step],   # C
        ec='k', cmap="gist_rainbow")# Seyi

    #ax2.quiver(0,  # x mean_heading_theta
    #        0,      # y max_r
    #        np.cos(mean_heading_theta-var_heading_theta),  # V
    #        np.sin(mean_heading_theta-var_heading_theta),    # U [0]
    #        color='yellow', scale=1)# 

    # quivers for polar plot
    ax2.quiver(theta[::step],  # x
        r[::step],      # y
        dx_[::step],    # U [0]
        dy_[::step],  # V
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
    #ax.set_title(title)
    if save == True:
        plt.savefig(title)
        #f"{np.unique(df_coordinates['Nest'])}_{np.unique(df_coordinates['Condition'])}_{np.unique(df_coordinates['ID'])}"
    
    plt.show()
    
    #return fig



def polarPlot_largeDF(df, specify=None, nest=None, indivcol = False):
    # handles the plotting of a large df with multiple seporable vars
    #ids = np.unique(df['ID'])
    if specify is not None:
        df = df[df['Condition']==specify]
    if nest is not None:
        df = df[df['Nest']==nest]
        
    max_len = max(df['frame'])

    df_justfames = df.loc[:, ['ID', 'frame']] 
    #df_justfames['ID'] = df_justfames['ID'].astype("int")
    framelist = df_justfames.groupby(['ID']).max()
    #print(framelist)
    #print(framelist[0][0])
    min_len = framelist.min()
    
    print(f"Fastest Ant: {int(min_len)} frames    Slowest Ant: {int(max_len)} frames")
    print(f"Fastest Ant: {int(min_len)/25} seconds    Slowest Ant: {int(max_len)/25} seconds")
    
    # I want the dynamic colour to be related to the condition. so do i need to split the df into condition type. then take the max len.
    conditions = [np.unique(df['Condition'])]
    conditions= conditions[0]
    
    for cond in conditions:
        print(cond)
        df_touse = df[df['Condition']== str(cond)]
        #print(np.unique([type(i) for i in df_touse['ID']]))
        
        max_len = max(df_touse['frame'])
        df_touse['ID'] = df_touse['ID'].astype(str)
        ids = np.unique(df_touse['ID'])
        
    
        #print(ids)
        for x in ids:    
            new_df = df_touse[df_touse['ID']== x]
            #filename = df_touse['Nest']
            print("number of frames: ", len(new_df['frame']))
            if indivcol:
                max_len = max(new_df['frame'])
            #print("max frames ", new_df['frame'], new_df['Condition'], x)
            create_polar_plot(new_df, max_len, title=f"{np.unique(new_df['Nest'])} {np.unique(new_df['Condition'])} {np.unique(new_df['ID'])} \n {max(new_df['frame'])} frames    / 25    =  {int(np.floor(((max(new_df['frame'])/25)%3600)/60))} : {((max(new_df['frame'])/25)%3600)%60:.2f}  m:s") 
#{(max(new_df['frame'])/25)/60:.2f}  {max(new_df['frame'])/25} seconds    = 

