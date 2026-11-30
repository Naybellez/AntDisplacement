# Functions used to create the site map for the ant tracking study

import matplotlib.pyplot as plt
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
from matplotlib.transforms import Affine2D
from PIL import Image
import numpy as np

def pol2cart(distangle):
    # transforms polar coordinates to Cartesian coordinates.
    # takes in tuple of radians and degrees
    # Returns coordinate as x, y
    dist, angle = distangle
    x = dist * np.sin(angle)
    y = dist * np.cos(angle)
    return x, y



def plot_pol2cart(distangle, image_path="", imname="", ax=None, marker="o",markersize=15,markeredgecolor='k',markerfacecolor='cyan'):
    # Required: distangle (polar coordinate position)
    # Optional: image_path, image_name -> provide path to image to use as marker
    #           ax -> axis to use, matplotlib marker attributes (marker, markersize, markeredgecolor, markerfacecolor)
    # plots a image or circle at single x,y coord
    # returns tuple of x, y
    if ax is None:
        ax = plt.gca()
    x, y = pol2cart(distangle)
    print(x, y)
    
    if len(imname) > 2:
        import cv2
        # Plot image if path provided, else plot a marker
        img = plt.imread(image_path+imname+".png")
        img = cv2.resize(img, (markersize,markersize))
        im = OffsetImage(img, zoom=1)
        ab = AnnotationBbox(im, (x,y), xycoords='data', frameon=False)
        ax.add_artist(ab)
    else:
        plt.plot(x, y, marker=marker, markersize=markersize, markeredgecolor=markeredgecolor, markerfacecolor=markerfacecolor)
    return(x, y)

def draw_details(distance, offset_labelpos, offset_tracks, path_colour, rotation, textsize, yadjust=0, linepos=None):
    import matplotlib.patheffects as pe
    # Handles placing map objects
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
    # Plots dashed straight line 
    # Takes in distangle (tuple of polar coordinates), ax,
    # optional: colour, offset (value)
    if ax is None:
        ax = plt.gca()
    x,y = pol2cart(distangle) # cartesian coords
    X = np.linspace(0,x, num=50) # create line for X
    X = [x+offset for x in X] # add offset
    Y = np.linspace(0, y, num=50) # create line for Y
    Y = [y+offset for y in Y] # add offset
    plt.plot(X, Y, linestyle='--', color=colour, alpha=0.5)
    return (X,Y)


def plot_releasemarker(release_location, msize, marker_colour=None, ax=None):
    # Handles plotting release marker type
    ax = plt.gca()

    if marker_colour is None:
        marker_colour = "#5BC7B8"

    plot_pol2cart(release_location, markerfacecolor=marker_colour, markersize=msize) # plot location marker 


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


class ImageHandler:
    # For legend creation. 
    # Images uased as markers can be displayed in the legend.
    def __init__(self, image_path, zoom=0.05):
        self.image_path = image_path
        self.zoom = zoom

    def legend_artist(self, legend, handlebox):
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
