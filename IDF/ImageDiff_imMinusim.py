from PIL import Image
import os
import cv2
import matplotlib.pyplot as plt

dataPath= "C:/Users/frogl/Downloads/IDSW_Centered/"

imageNAme = "IDSW008_310524_0925_W_0220_O.jpg"

#image = Image.open(dataPath+imageNAme)
#image2 =  Image.open(dataPath+imageNAme)
image = cv2.imread(dataPath+imageNAme)
image =  cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
image2 = cv2.imread(dataPath+imageNAme)
image2 =  cv2.cvtColor(image2,cv2.COLOR_BGR2RGB)
diff_image = image - image2

#plt.imshow(diff_image)
#plt.show()
"""
r = im[:,:,2]
g = im[:,:,1]
b = im[:,:,0]
"""

r = image[:,:,0]
g = image[:,:,1]
b = image[:,:,2]

#print("len r", len(image[:,:,0]))
#print(len(g[0]))
#print(g[0])
#print(type(g[0]))
#print(sum(g))


#print(sum(g.flatten()))

av_r = image[:,:,0].mean()
print("average R: ",av_r)

print(image.shape)



def ImageChannelSum(image):
    width, height, channels = image.shape

    r=0
    g=0
    b=0
    for w in range(width):
        for h in range(height):
            _r = int(image[w,h,0])
            _g = int(image[w,h,1])
            _b = int(image[w,h,2])
            r += _r
            b += _b
            g += _g

    #print(r)
    #print(g)
    #print(b)
    plt.bar(['r', 'g', 'b'],[r, g, b])
    plt.show()