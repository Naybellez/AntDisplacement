# invert the circular panoramas
import matplotlib.pyplot as plt
import numpy as np
import cv2
from PIL import Image

donutHole = False
# source directory
image_path  = "C:/Users/frogl/Downloads/Box_out/N1/circ_aug/"
# file identifier
or1_image = "AbbotsWoods_N1_160824_1402_S5mN_OnTrailRelease_0758"
offr1_image = "AbbotsWoods_N1_160824_1402_N5mN_OffTrailRelease_0759"
unfam_image = "AbbotsWoods_N1_160824_1402_5mN_UnfamiliarRelease_0762"

images = [or1_image, offr1_image, unfam_image] 

for image in images:

    # read image
    read_image = cv2.imread(image_path+or1_image+'.png')
    # get sizes of original
    h, w = read_image.shape[:2]

    # get the centre coordinates
    cx, cy = w//2, h//2
    old_r = min(cx, cy) # take the min

    # circular hole in center like a donut
    donut_size = 0.25
    donut_radius = old_r * donut_size

    #coordinate map
    y, x = np.indices((h, w)) # creates array representing indices of grid
    dx = x - cx # difference in x
    dy = y - cy # diff in y

    r = np.sqrt(dx**2 + dy**2) # distance
    theta = np.arctan2(dy, dx) # convert cartesian to polar coords. theta = angle.

    # Inversion 
    # create new radius value for inverting the image
    if not donutHole:
        new_r = old_r - r
    else: # takes into account donut hole
        r_norm = r / old_r
        new_r = donut_radius + (1 - r_norm) * (old_r - donut_radius)

    # Truncate
    if not donutHole:
        # truncate values within bounds
        new_r = np.clip(new_r, 0, old_r)
    else:
        # truncate with donut hole offset
        new_r[r > old_r] = 0

    # Create polar map coordinates
    map_x = cx + new_r * np.cos(theta)
    map_y = cy + new_r * np.sin(theta)




    remapped_img = cv2.remap(read_image,
                        map_x.astype(np.float32),
                        map_y.astype(np.float32),
                        interpolation=cv2.INTER_LINEAR,
                        borderMode=cv2.BORDER_CONSTANT)

    if donutHole:
        remapped_img[r < donut_radius] = 0

    remapped_pil = Image.fromarray(remapped_img)
    remapped_pil.save(image_path+image+"INVERTED"+'.png')
    #plt.imshow(remapped_img)
    #plt.savefig(image_path+image+"INVERTED"+'.png', dpi=500)

plt.imshow(remapped_img)
plt.show()