from PIL import Image, ImageDraw
import numpy as np

import matplotlib.pyplot as plt

directory = "C:/Users/frogl/Downloads/Box_out/N1/circ/"

on_trail = "AbbotsWoods_N1_160824_1402_S5mN_OnTrailRelease_0758"
off_trail = "AbbotsWoods_N1_160824_1402_N5mN_OffTrailRelease_0759"
unfam = "AbbotsWoods_N1_160824_1402_5mN_UnfamiliarRelease_0762"

images = [on_trail, off_trail, unfam]

for image in images:
    orig_img = Image.open(directory+image+".jpg")

    height, width = orig_img.size

    npimage = np.array(orig_img)

    bevel_img = Image.new('L', orig_img.size, 0)

    draw = ImageDraw.Draw(bevel_img)

    draw.pieslice([0,0,height,width],0,360,fill=255)

    np_new = np.array(bevel_img)

    npImage = np.dstack((npimage, np_new))

    final_img = Image.fromarray(npImage)

    final_img.thumbnail((500,500))

    final_img.save("C:/Users/frogl/Downloads/Box_out/N1/circ_aug/"+image+".png")
plt.imshow(final_img)
plt.show()
