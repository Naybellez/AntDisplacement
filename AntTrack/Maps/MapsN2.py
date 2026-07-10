import matplotlib.pyplot as plt
import numpy as np
import AntTrack.Maps.N2_distDir as N2
from AntTrack.Maps.map_funcs import plot_tracks, plot_pol2cart, plot_vector, pol2cart, plot_heading_triangle, ImageHandler, plot_releasemarker, draw_details
from AT_plots import rel2Nest


tree = "Tree"
nest = "Nest"

# Set up figure
figsize = 35 # 40
compasp = figsize-10
fig = plt.figure(figsize=(figsize,figsize))
compassCenter = (-figsize +5,compasp)  # x, y

offset = 0.6
msize = 30
textsize = 20
treesize = 125
nestsize = 65
compassFontSize = 30
compassLW = 8.5
trianglesize = 20

s = figsize/2
plt.xlim(-s*2, s*2-5)#
plt.ylim(-s/2, s*2-5)


# Plot important features
#plot_pol2cart(N2.Nest, markerfacecolor='brown', markeredgecolor='red',)
# Nest # Tree
plot_pol2cart(N2.Nest,imname=nest,markerfacecolor='brown', markeredgecolor='red', markersize=nestsize) 
plot_pol2cart(N2.MainTree, imname=tree,markerfacecolor='green', markeredgecolor='green', markersize=treesize)
# plot the main foraging route
draw_details(N2.MainTree, offset_tracks=0.01, offset_labelpos=0.6, path_colour=N2.MainTree_colour, rotation=-56, textsize=textsize)

# plot distances to release sites # plot distances to release sites
# On Route 1
draw_details(N2.OR1, offset_tracks=0,offset_labelpos=-1, path_colour=N2.OR1_colour, rotation=-30, textsize=textsize, linepos=46)
draw_details(N2.OR1B, offset_tracks=0,offset_labelpos=-0.8, path_colour=N2.OR1B_colour, rotation=-30, textsize=textsize, linepos=34)
draw_details(N2.OR1C, offset_tracks=0,offset_labelpos=-0.6, path_colour=N2.OR1C_colour, rotation=-30, textsize=textsize, linepos=35)
draw_details(N2.ofR1, offset_tracks=0,offset_labelpos=-0.5, path_colour=N2.ofR1_colour, rotation=95, textsize=textsize, linepos=33)
draw_details(N2.OR2, offset_tracks=0,offset_labelpos=-0.5, path_colour=N2.OR2_colour, rotation=105, textsize=textsize)
draw_details(N2.unfam1, offset_tracks=0,offset_labelpos= 0.6, path_colour=N2.unfam1_colour, rotation=-5, textsize=textsize)
draw_details(N2.unfam2, offset_tracks=0,offset_labelpos= 3, path_colour=N2.unfam2_colour, rotation=40, textsize=textsize)
draw_details(N2.unfam3, offset_tracks=0,offset_labelpos= 1, path_colour=N2.unfam3_colour, rotation=45, textsize=textsize, yadjust=1)


# Plot the release sites
ax = plt.gca()
# Releases
"""
OR1H
OR1BH
ofR1H
unfam1H
"""

plot_releasemarker(N2.OR1B, N2.OR1BH, marker_colour = N2.OR1B_colour, msize=msize, trianglesize=trianglesize, gap=15)
plot_releasemarker(N2.OR1, N2.OR1H, marker_colour = N2.OR1_colour, msize=msize, trianglesize=trianglesize, gap=10)

plot_releasemarker(N2.OR1C,N2.ORCH, marker_colour=N2.OR1C_colour, msize=msize,trianglesize=trianglesize)

plot_releasemarker(N2.ofR1, N2.ofR1H, marker_colour = N2.ofR1_colour, msize=msize, trianglesize=trianglesize)
plot_pol2cart(N2.OR2, markerfacecolor=N2.OR2_colour, markersize=msize) # plot location marker (blue circle markersize =15)
plot_releasemarker(N2.unfam1, N2.unfam1H, marker_colour = N2.unfam1_colour, msize=msize, trianglesize=trianglesize)
plot_releasemarker(N2.unfam2,N2.unfam2H, marker_colour=N2.unfam2_colour, msize=msize,trianglesize=trianglesize, gap=20) # plot location marker (blue circle markersize =15)
plot_releasemarker(N2.unfam3,N2.unfam3H, marker_colour=N2.unfam3_colour, msize=msize,trianglesize=trianglesize, gap=10) # plot location marker (blue circle markersize =15)


######## Create COMPASS in the corner ##############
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
    plt.text(*text_pos, lab, ha='center', va='center', fontsize=compassFontSize)
    
# LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND # LEGEND 
# --- Standard cyan location markers ---
from matplotlib.lines import Line2D
import matplotlib.patches as mpatches
msize = msize/2
"""
Nest
MainTree
OR1B-
OR1-
OR1C-
ofR1-
OR2
unfam1
unfam2
unfam3
"""
legend_elements = [
      Line2D([0], [0], marker='o', color='w', markerfacecolor=N2.OR1B_colour,
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='On-route 1B'),
       Line2D([0], [0], marker='o', color='w', markerfacecolor=N2.OR1_colour,
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='On-route 1'),
        Line2D([0], [0], marker='o', color='w', markerfacecolor=N2.OR1C_colour,
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='On-route 1C'),
        Line2D([0], [0], marker='o', color='w', markerfacecolor=N2.ofR1_colour,
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='Off-route 1'),
        Line2D([0], [0], marker='o', color='w', markerfacecolor=N2.OR2_colour,
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='On-route 2'),
        Line2D([0], [0], marker='o', color='w', markerfacecolor=N2.unfam1_colour,
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='Distant 1'),
        Line2D([0], [0], marker='o', color='w', markerfacecolor=N2.unfam2_colour,
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='Distant 2'),
        Line2D([0], [0], marker='o', color='w', markerfacecolor=N2.unfam3_colour,
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='Distant 3'),
]
"""
Line2D([0], [0], marker=(3, 0, 0),color='none', markerfacecolor='orange',
           markeredgecolor='black', markeredgewidth=0.8,
           markersize=msize, label='Mean Heading Direction'),
"""
tree_handle  = mpatches.Patch(label='Tree')
nest_handle  = mpatches.Patch(label='Nest')

legend_elements += [tree_handle, nest_handle]

handler_map = {
    tree_handle: ImageHandler('tree.png', zoom=0.1),
    nest_handle: ImageHandler('nest.png', zoom=0.1),
}

ax.legend(handles=legend_elements, handler_map=handler_map,
          loc='lower right', frameon=True, fontsize=textsize, labelspacing=0.75, borderpad=0.3)

# SET BACKGROUND TO GREEN # SET BACKGROUND TO GREEN # SET BACKGROUND TO GREEN # SET BACKGROUND TO GREEN 
ax.set_facecolor("#E8FAD2")
# REMOVE AXIS TICKS # REMOVE AXIS TICKS # REMOVE AXIS TICKS # REMOVE AXIS TICKS 
ax.set_yticklabels([])
ax.set_xticklabels([])
# SET ASPECT RATIO TO SQAURE # SET ASPECT RATIO TO SQAURE # SET ASPECT RATIO TO SQAURE # SET ASPECT RATIO TO SQAURE 

plt.gca().set_aspect('equal', adjustable='box')
# SAVE AND SHOW # SAVE AND SHOW # SAVE AND SHOW # SAVE AND SHOW # SAVE AND SHOW # SAVE AND SHOW 

plt.savefig("C:/Users/frogl/OneDrive/Desktop/plotting_tree/MapN2"+".jpg", format='jpg', bbox_inches="tight", dpi=500)

plt.show()