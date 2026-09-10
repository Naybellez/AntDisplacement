import matplotlib.pyplot as plt
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
import numpy as np


#image_path  = "C:/Users/frogl/Downloads/Box_out/N1/circ_aug/"
#or1_image = "AbbotsWoods_N1_160824_1402_S5mN_OnTrailRelease_0758"
#offr1_image = "AbbotsWoods_N1_160824_1402_N5mN_OffTrailRelease_0759"
#unfam_image = "AbbotsWoods_N1_160824_1402_5mN_UnfamiliarRelease_0762"

tree = "Tree"
nest = "Nest"

# Set up figure
fig = plt.figure(figsize=(40,40))
s = 20
plt.xlim(-s,s*2)
plt.ylim(-s,s*2)

# Distance, Angle   for important sites
# Focus trail and trail 2 are 115 degrees apart
Nest = 0, np.deg2rad(0)
OR1 = 5, np.deg2rad(136) # SE
MainTree = 15, np.deg2rad(136) # SE

ofR1 = 5, np.deg2rad(191) # S
OR2 = 5, np.deg2rad(21)  # N
tree2 = 15, np.deg2rad(21) # N
unfam =37, np.deg2rad(34) # 11


def pol2cart(distangle):
    dist, angle = distangle
    x = dist * np.sin(angle)
    y = dist * np.cos(angle)
    #plt.plot(x, y, marker=marker, markersize=markersize, markeredgecolor=markeredgecolor, markerfacecolor=markerfacecolor)
    return(x, y)

def plot_pol2cart(distangle,imname="",ax=None, marker="o",markersize=20,markeredgecolor='k',markerfacecolor='cyan'):
    # plots a circle or image at single x,y coord
    import cv2
    if ax is None:
        ax = plt.gca()
    x, y = pol2cart(distangle)
    
    """if len(imname) > 2:
        plt.plot(x, y, marker=marker, markersize=markersize, markeredgecolor=markeredgecolor, markerfacecolor=markerfacecolor)
        img = plt.imread(image_path+imname+".png")
        img = cv2.resize(img, (25,25))
        im = OffsetImage(img, zoom=1)
        ab = AnnotationBbox(im, (x,y), xycoords='data', frameon=False)
        ax.add_artist(ab)
    else:"""
    plt.plot(x, y, marker=marker, markersize=markersize, markeredgecolor=markeredgecolor, markerfacecolor=markerfacecolor)
    #plt.plot(x, y, marker=marker, markersize=markersize, markeredgecolor=markeredgecolor, markerfacecolor=markerfacecolor)
    return(x, y)

def plot_tracks(distangle, ax=None):
    if ax is None:
        ax = plt.gca()
    x,y = pol2cart(distangle)
    X = np.linspace(0,x, num=50)
    Y = np.linspace(0, y, num=50)
    plt.plot(X, Y, linestyle='--', color='pink')
    

# plot the two main foraging routes
plot_tracks(MainTree)
plot_tracks(tree2)

# Plot important features
plot_pol2cart(Nest,imname=nest,markerfacecolor='brown', markeredgecolor='red',)
plot_pol2cart(MainTree, imname=tree, markerfacecolor='green', markeredgecolor='green')
plot_pol2cart(tree2, imname=tree, markerfacecolor='green', markeredgecolor='green')

# Plot the release sites
#plot_pol2cart(OR1,imname=or1_image, markersize=10)
#plot_pol2cart(ofR1, imname=offr1_image, markersize=10)
#plot_pol2cart(OR2, markersize=10)
#plot_pol2cart(unfam,imname=unfam_image, markersize=10)


#plt.annotate()

# add NSEW compass
# ax2.annotate("", xy=(mean_heading_theta, annotation_offset+Arrowx), 
# xytext=(mean_heading_theta, annotation_offset+Arrowy), arrowprops=dict(arrowstyle='simple', color='b'), annotation_clip=False)#

# Create compass in the corner
compassAngles=[np.deg2rad(0), np.deg2rad(90), np.deg2rad(180), np.deg2rad(270)]
compassPlotDist = 2.4
labelOffset = 0.7
compassCenter = (30,30)
comapssLabels = ["N", "E", "S", "W"]
# get the compass arrows drawn in
for ang, lab in zip(compassAngles, comapssLabels):
    dx, dy = pol2cart((compassPlotDist, ang))
    arrTip = (compassCenter[0]+dx, compassCenter[1]+dy)

    lx, ly = pol2cart((compassPlotDist+labelOffset, ang))
    label_pos = (compassCenter[0]+lx, compassCenter[1]+ly)
    plt.annotate("",
                 xy=arrTip,
                 xytext=compassCenter,
                 arrowprops=dict(arrowstyle='->', lw=1.5),
                 ha='center',
                 va='center')
    # Add the letters to the compas
    tx, ty = pol2cart((3.4, ang))
    text_pos = (compassCenter[0]+tx), compassCenter[1]+ty
    plt.text(*text_pos, lab, ha='center', va='center', fontsize=12)
    

plt.gca().set_aspect('equal', adjustable='box')

plt.show()