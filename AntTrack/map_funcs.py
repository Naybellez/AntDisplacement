
import matplotlib.pyplot as plt
from matplotlib.offsetbox import OffsetImage, AnnotationBbox

import numpy as np

def pol2cart(distangle):
    dist, angle = distangle
    x = dist * np.sin(angle)
    y = dist * np.cos(angle)
    return x, y



def plot_pol2cart(distangle,imname="",image_path="", ax=None, marker="o",markersize=15,markeredgecolor='k',markerfacecolor='cyan'):
    # plots a circle or image at single x,y coord
    import cv2
    if ax is None:
        ax = plt.gca()
    x, y = pol2cart(distangle)
    print(x, y)
    
    if len(imname) > 2:
        #plt.plot(x, y, marker=marker, markersize=markersize, markeredgecolor=markeredgecolor, markerfacecolor=markerfacecolor)
        img = plt.imread(image_path+imname+".png")
        img = cv2.resize(img, (markersize,markersize))
        im = OffsetImage(img, zoom=1)
        ab = AnnotationBbox(im, (x,y), xycoords='data', frameon=False)
        ax.add_artist(ab)
    else:
        plt.plot(x, y, marker=marker, markersize=markersize, markeredgecolor=markeredgecolor, markerfacecolor=markerfacecolor)
    #plt.plot(x, y, marker=marker, markersize=markersize, markeredgecolor=markeredgecolor, markerfacecolor=markerfacecolor)
    return(x, y)
def draw_details(distance, offset_labelpos, offset_tracks, path_colour, rotation, textsize, yadjust=0, linepos=None):
    import matplotlib.patheffects as pe
    coords = plot_tracks(distance, offset=offset_tracks, colour=path_colour)
    if linepos is None:
        middle = int(len(coords[0])/2)
    else:
        middle = linepos
    label_position = coords[0][middle]+offset_labelpos, coords[1][middle]+offset_labelpos+yadjust
    #label_position = coords[0][-1]+offset_labelpos, coords[1][-1]+offset_labelpos+yadjust
    #label_position = int(len(coords[0]))
    plt.text(*label_position, f"{distance[0]}m", ha='center', va='center', fontsize=textsize, weight='bold', c= path_colour, rotation=rotation, path_effects=[pe.withStroke(linewidth=2, foreground='grey')])

def plot_tracks(distangle, ax=None, colour='pink', offset=0):
    if ax is None:
        ax = plt.gca()
    x,y = pol2cart(distangle)
    X = np.linspace(0,x, num=50)
    X = [x+offset for x in X]
    Y = np.linspace(0, y, num=50)
    Y = [y+ offset for y in Y]
    plt.plot(X, Y, linestyle='--', color=colour, alpha=0.5)
    return (X,Y)

def plot_vector(release, tree):
    orx, ory = pol2cart(release) # coords of on route 1 release
    tx, ty = pol2cart(tree)
    #relatve_angle = np.arctan2(tx-orx,ty-ory)
    #orTx, orTy = pol2cart((OR1[0], relatve_angle))
    X_lin = np.linspace(orx,tx, num=20)
    y_lin = np.linspace(ory,ty, num=20)
    plt.plot(X_lin, y_lin, 'r+')


import matplotlib.markers as mmarkers
from matplotlib.transforms import Affine2D
def plot_releasemarker(release_location, mean_heading, msize, trianglesize, marker_colour=None, ax=None, gap=20):
    from AT_plots import rel2Nest
    ax = plt.gca()

    if marker_colour is None:
        marker_colour = "#5BC7B8"

    plot_pol2cart(release_location, markerfacecolor=marker_colour, markersize=msize) # plot location marker (blue circle markersize =15)
    ox, oy = pol2cart(release_location)
    hrad = rel2Nest(mean_heading)
    #hrad = mean_heading
    #plot_heading_triangle(ax, ox, oy, hrad, gap=gap, marker_size=trianglesize)

def plot_heading_triangle(ax, ox, oy, heading_deg, color='orange', marker_size=25, gap=8):
    """
    Plot a filled triangle just outside a circular marker pointing in compass heading direction.
    """
    # Convert compass heading to math angle
    offset = 90
    hrad = np.deg2rad(offset - heading_deg)
    dx = np.cos(hrad)
    dy = np.sin(hrad)

    # Compute data-units-per-point
    fig = ax.get_figure()
    fig_w, fig_h = fig.get_size_inches()
    ax_pos = ax.get_position()
    du_per_pt_x = (ax.get_xlim()[1] - ax.get_xlim()[0]) / (ax_pos.width * fig_w * 72)
    du_per_pt_y = (ax.get_ylim()[1] - ax.get_ylim()[0]) / (ax_pos.height * fig_h * 72)

    offset_pts = marker_size / 2 + gap
    tx = ox + offset_pts * du_per_pt_x * dx
    ty = oy + offset_pts * du_per_pt_y * dy

    # Rotate triangle marker: matplotlib's triangle_up (^) points up by default
    # Rotate by the math angle to point in heading direction
    rotation_deg = offset - heading_deg  # same conversion as hrad but in degrees
    marker_transform = Affine2D().rotate_deg(rotation_deg)

    ax.plot(tx, ty, marker=(3, 0, rotation_deg-offset), markersize=marker_size,
            color=color, linestyle='None', markeredgecolor='black', markeredgewidth=1,clip_on=False)




from matplotlib.offsetbox import OffsetImage, AnnotationBbox
from PIL import Image

class ImageHandler:
    def __init__(self, image_path, zoom=0.05):
        self.image_path = image_path
        self.zoom = zoom

    def legend_artist(self, legend, orig_handle, fontsize, handlebox):
        img = np.array(Image.open(self.image_path))
        oi = OffsetImage(img, zoom=self.zoom)
        oi.image.axes = legend.axes  # important - link to the axes
        ab = AnnotationBbox(oi, xy=(0.5, 0.5),  # centre of handlebox
                            xycoords=handlebox,
                            boxcoords=handlebox,
                            frameon=False,
                            pad=0)
        handlebox.add_artist(ab)
        return ab
