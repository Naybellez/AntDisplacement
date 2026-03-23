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

plt.imshow(diff_image)
plt.show()

