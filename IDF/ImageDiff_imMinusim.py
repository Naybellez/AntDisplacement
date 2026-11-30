import cv2
import matplotlib.pyplot as plt

local_path = "../.././"
dataPath= local_path+"/IDSW_Centered/"

imageNAme = "IDSW008_310524_0925_W_0220_O.jpg"


image = cv2.imread(dataPath+imageNAme)
image =  cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
image2 = cv2.imread(dataPath+imageNAme)
image2 =  cv2.cvtColor(image2,cv2.COLOR_BGR2RGB)
diff_image = image - image2

r = image[:,:,0]
g = image[:,:,1]
b = image[:,:,2]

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

    plt.bar(['r', 'g', 'b'],[r, g, b])
    plt.show()