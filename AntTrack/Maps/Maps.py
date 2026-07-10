import matplotlib.pyplot as plt
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
import numpy as np
from AntTrack.Maps.map_funcs import plot_tracks, plot_pol2cart, plot_vector, pol2cart, plot_heading_triangle, ImageHandler, plot_releasemarker, draw_details
import AntTrack.Maps.N1_distDir as N1
from AT_plots import rel2Nest

"""
From releases towards nest it was more or leas a straight line within the trail. 
Beeline vs trail to tree differ slightly but I would just try to have a wide coloured shade (similar to my snac talk slide) that has the releases in it and ends ar the trees. 
You can say in the figure legend that trail is not showing accurate trail width and edges. 
I would just try to do it and see how it looks and then decide if there is a clear way of doinh it or not.

"""

image_path  = "C:/Users/frogl/Downloads/Box_out/N1/circ_aug/"
or1_image = "AbbotsWoods_N1_160824_1402_S5mN_OnTrailRelease_0758"
offr1_image = "AbbotsWoods_N1_160824_1402_N5mN_OffTrailRelease_0759"
unfam_image = "AbbotsWoods_N1_160824_1402_5mN_UnfamiliarRelease_0762"

tree = "Tree"
tree2 = "tree2"
nest = "Nest"

# Set up figure
figsize = 35 # 40
compasp = figsize-10
fig = plt.figure(figsize=(figsize,figsize))
compassCenter = (compasp,compasp)

offset = 0.6
msize = 60
textsize = 40
treesize = 125
nestsize = 65
compassFontSize = 45
compassLW = 8.5
trianglesize = 25

s = figsize/2
plt.xlim(-s,s*2)
plt.ylim(-s,s*2)

# plot the two main foraging routes
#MainTCoods = plot_tracks(N1.MainTree, offset=0.1)
#Tree2Coords = plot_tracks(N1.tree2, offset=0.1)


# Main Tree
draw_details(N1.MainTree, offset_tracks=0.1, offset_labelpos=0.6, path_colour=N1.MainTree_colour, rotation=-50, textsize=textsize, linepos=30)
# Second Tree
draw_details(N1.tree2, offset_tracks=0, offset_labelpos=-1.3, path_colour=N1.MainTree_colour, rotation=70, textsize=textsize, linepos=35)
draw_details(N1.OR1, offset_tracks=0, offset_labelpos=0.6, path_colour=N1.OR1_colour, rotation=-50, textsize=textsize)
# Off Route 1
draw_details(N1.ofR1, offset_tracks=0, offset_labelpos=-1, path_colour=N1.ofR1_colour, rotation=75, textsize=textsize, linepos=15)
# On Route 2
draw_details(N1.OR2, offset_tracks=0, offset_labelpos=-1, path_colour=N1.OR2_colour, rotation=70, textsize=textsize, linepos=40)
draw_details(N1.unfam, offset_tracks=0, offset_labelpos=-2, path_colour=N1.unfam_colour, rotation=60, textsize=textsize,linepos=30)

# Plot important features
plot_pol2cart(N1.Nest,imname=nest,markerfacecolor='brown', markeredgecolor='red', markersize=nestsize) 
plot_pol2cart(N1.MainTree, imname=tree, markerfacecolor='green', markeredgecolor='green', markersize=treesize)
plot_pol2cart(N1.tree2, imname=tree2, markerfacecolor='green', markeredgecolor='green', markersize=treesize)

# Plot the release sites
ax = plt.gca()
plot_releasemarker(N1.OR1, N1.OR1H[1], marker_colour = N1.OR1_colour, msize=msize, trianglesize=trianglesize)
plot_releasemarker(N1.ofR1, N1.ofR1H[1], marker_colour = N1.ofR1_colour, msize=msize, trianglesize=trianglesize)
plot_releasemarker(N1.OR2, N1.OR2H[1], marker_colour = N1.OR2_colour, msize=msize, trianglesize=trianglesize)
plot_releasemarker(N1.unfam, N1.unfamH[1], marker_colour = N1.unfam_colour, msize=msize, trianglesize=trianglesize)


# testing relative T pos
#plot_vector(N1.OR1, N1.MainTree)
#plot_vector(N1.ofR1, N1.MainTree)
#plot_vector(N1.OR2, N1.MainTree)
#plot_vector(N1.unfam, N1.MainTree)

# add NSEW compass # add NSEW compass # add NSEW compass # add NSEW compass # add NSEW compass 
# Create compass in the corner
compassAngles=[np.deg2rad(0), np.deg2rad(90), np.deg2rad(180), np.deg2rad(270)]
compassPlotDist = 2.4
labelOffset = 0.7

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
                 arrowprops=dict(arrowstyle='->', lw=compassLW),
                 ha='center',
                 va='center')
    # Add the letters to the compas
    tx, ty = pol2cart((3.4, ang))
    text_pos = (compassCenter[0]+tx), compassCenter[1]+ty
    plt.text(*text_pos, lab, ha='center', va='center', fontsize=compassFontSize)#12
    

# LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND 
# --- Standard cyan location markers ---
from matplotlib.lines import Line2D
import matplotlib.patches as mpatches
msize = msize/2
legend_elements = [
       Line2D([0], [0], marker='o', color='w', markerfacecolor=N1.OR1_colour,
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='On-route 1'),

       Line2D([0], [0], marker='o', color='w', markerfacecolor=N1.ofR1_colour,
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='Off-route 1'),

       Line2D([0], [0], marker='o', color='w', markerfacecolor=N1.OR2_colour,
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='On-route 2'),

       Line2D([0], [0], marker='o', color='w', markerfacecolor=N1.unfam_colour,
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='Distant'),
]
"""
Line2D([0], [0], marker=(3, 0, 0),color='none', markerfacecolor='orange',
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='Mean Heading Direction'),
"""
# --- PNG image entries ---
tree_handle  = mpatches.Patch(label='Tree 1')
tree_handle2  = mpatches.Patch(label='Tree 2')
nest_handle  = mpatches.Patch(label='Nest')

legend_elements += [tree_handle, tree_handle2, nest_handle]

handler_map = {
    tree_handle: ImageHandler('tree.png', zoom=0.2),
    tree_handle2: ImageHandler('tree2.png', zoom=0.2),
    nest_handle: ImageHandler('nest.png', zoom=0.5),
}

ax.legend(handles=legend_elements, handler_map=handler_map,
          loc='upper left', frameon=True, fontsize=40, labelspacing=1.5, borderpad=0.8)

# SET BACKGROUND TO GREEN # SET BACKGROUND TO GREEN # SET BACKGROUND TO GREEN # SET BACKGROUND TO GREEN 
ax.set_facecolor("#E8FAD2")

# SET ASPECT RATIO TO SQAURE # SET ASPECT RATIO TO SQAURE # SET ASPECT RATIO TO SQAURE # SET ASPECT RATIO TO SQAURE 
plt.gca().set_aspect('equal', adjustable='box')
# REMOVE AXIS TICKS # REMOVE AXIS TICKS # REMOVE AXIS TICKS # REMOVE AXIS TICKS 
ax.set_yticklabels([])
ax.set_xticklabels([])
# SAVE AND SHOW # SAVE AND SHOW # SAVE AND SHOW # SAVE AND SHOW # SAVE AND SHOW # SAVE AND SHOW 
#ax.axis('off')
plt.savefig("C:/Users/frogl/OneDrive/Desktop/plotting_tree/MapN1_c"+".jpg", format='jpg', bbox_inches="tight", dpi=500)
#plt.show()