import Checking_sorteddata_findPatterns as Sorted
from PIL import Image, ImageChops
import numpy as np

# Location 1
"""fig = plt.figure(figsize=(8,6))
ax = fig.add_subplot(121)
ax2 = fig.add_subplot(122)
ax.imshow(Image.open(dataPath+loc1_refImage))
ax2.imshow(Image.open(dataPath+SortedLoc1[1][96]))
plt.show()
"""


def get_sorted(loctionNumber):
    if loctionNumber == 1:
        return Sorted.SortedLoc1, Sorted.loc1_refImage, Sorted.Loc1_outlierIndexes, Sorted.Loc1_InlierIndexes
    elif loctionNumber == 2:
        return Sorted.SortedLoc2, Sorted.loc2_refImage, Sorted.Loc2_outlierIndexes, Sorted.Loc2_InlierIndexes
    elif loctionNumber == 3:
        return Sorted.SortedLoc3, Sorted.loc3_refImage, Sorted.Loc3_outlierIndexes, Sorted.Loc3_InlierIndexes
    elif loctionNumber == 4:
        return Sorted.SortedLoc4, Sorted.loc4_refImage, Sorted.Loc4_outlierIndexes, Sorted.Loc4_InlierIndexes
    elif loctionNumber == 5:
        return Sorted.SortedLoc5, Sorted.loc5_refImage, Sorted.Loc5_outlierIndexes, Sorted.Loc5_InlierIndexes
    elif loctionNumber == 6:
        return Sorted.SortedLoc6
    elif loctionNumber == 7:
        return Sorted.SortedLoc7, Sorted.loc7_refImage, Sorted.Loc7_outlierIndexes, Sorted.Loc7_InlierIndexes
    elif loctionNumber == 8:
        return Sorted.SortedLoc8, Sorted.loc8_refImage, Sorted.Loc8_outlierIndexes, Sorted.Loc8_InlierIndexes
    elif loctionNumber == 9:
        return Sorted.SortedLoc9, Sorted.loc9_refImage, Sorted.Loc9_outlierIndexes, Sorted.Loc9_InlierIndexes
    elif loctionNumber == 10:
        return Sorted.SortedLoc10, Sorted.loc10_refImage, Sorted.Loc10_outlierIndexes, Sorted.Loc10_InlierIndexes
    elif loctionNumber == 11:
        return Sorted.SortedLoc11, Sorted.loc11_refImage, Sorted.Loc11_outlierIndexes, Sorted.Loc11_InlierIndexes
    else:
        print("get_sorted: UNRECOGNISED VALUE INPUTTED")

def ImageChannelSum(image, ax):
        import matplotlib.pyplot as plt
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
        r = r/(width*height)
        g = g/(width*height)
        b = b/(width*height)
        #print(r)
        #print(g)
        #print(b)
        ax.bar(['r', 'g', 'b'],[r, g, b])
        #plt.show()

def plot_ImageDiff(location:int):
    import matplotlib.pyplot as plt
    from matplotlib.gridspec import GridSpec
    from PIL import Image
    import cv2

    title_y = 1.1
    
    sortedLoc, referenceImage, outlier_indexes, inlier_indexes = get_sorted(location)
    k = len(outlier_indexes)+1
    columns = 4 # 8 if including channel bar graph
    fig = plt.figure(figsize=(columns, k+2)) # w, h
    gs = GridSpec(k+2,4, figure=fig, height_ratios=[1]+[1]*(k-1)+[0.5, 0.5], hspace=0.000001, wspace=0.1) #
    # 22
    ax = fig.add_subplot(gs[0,:])
    ax.imshow(Image.open(Sorted.dataPath+referenceImage))
    ax.get_xaxis().set_visible(False)
    ax.get_yaxis().set_visible(False)
    ax.patch.set_linewidth(4)
    ax.patch.set_edgecolor('#0A5AFA')
    ax.set_title("Reference Image", fontsize=8, c="#0A5AFA", y=1)

    for idx, i in enumerate(outlier_indexes):
        print("i",i)
        print(len(sortedLoc[1]))
        # 10 cols from 5
        axa1 = fig.add_subplot(gs[idx+1,:2])#(k, 2, idx+1)
        axa2 = fig.add_subplot(gs[idx+1,2:4])#(k, 2, idx+2)
        #axa3 = fig.add_subplot(gs[idx+1, -1])

        axb1 = fig.add_subplot(gs[-2, 0])
        axb2 = fig.add_subplot(gs[-2, 1])
        axb3 = fig.add_subplot(gs[-2, 2])
        axb4 = fig.add_subplot(gs[-2, 3])

        
        axc1 = fig.add_subplot(gs[-1, 0])
        axc2 = fig.add_subplot(gs[-1, 1])
        axc3 = fig.add_subplot(gs[-1, 2])
        axc4 = fig.add_subplot(gs[-1, 3])
        #axc1 = fig.add_subplot(gs[-1, 0])
        #axc1U = fig.add_subplot(gs[-1, 1])
        #axc2 = fig.add_subplot(gs[-1, 2])
        #axc2U = fig.add_subplot(gs[-1, 3])
        #axc3 = fig.add_subplot(gs[-1, 4])
        #axc3U = fig.add_subplot(gs[-1, 5])
        #axc4 = fig.add_subplot(gs[-1, 6])
        #axc4U = fig.add_subplot(gs[-1, 7])

        axa1.imshow(Image.open(Sorted.dataPath+sortedLoc[1][i+1]))
        axa2.imshow(cv2.cvtColor((cv2.imread(Sorted.dataPath+sortedLoc[1][i+1]) - cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB))
        #ImageChannelSum(cv2.cvtColor((cv2.imread(Sorted.dataPath+sortedLoc[1][i+1]) - cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB), axa3)
        
        diff = ImageChops.difference(Image.open(Sorted.dataPath+sortedLoc[1][i+1]), Image.open(Sorted.dataPath+referenceImage))
        #axa3.set_title(np.array(diff).sum())

        #ax2.imshow(cv2.cvtColor((cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB) - cv2.imread(Sorted.dataPath+sortedLoc[1][i]))
        axa1.get_xaxis().set_visible(False)
        axa1.get_yaxis().set_visible(False)
        axa2.get_xaxis().set_visible(False)
        axa2.get_yaxis().set_visible(False)

        if idx ==0: 
            axa1.set_title("Comparison Image", ha='center', va='top', fontsize=8, c = "#FA0A5A", y=title_y)
            axa2.set_title("Comparison Minus Reference", ha='center', va='top', fontsize=8, c="#60099A", y= title_y)
        axa1.patch.set_linewidth(4)
        axa1.patch.set_edgecolor('#FA0A5A')
        axa2.patch.set_linewidth(4)
        axa2.patch.set_edgecolor('#60099A')

        # inlier images
        #for kdx, k in enumerate(inlier_indexes):
        axb1.imshow(Image.open(Sorted.dataPath+sortedLoc[1][inlier_indexes[0]]))
        axb2.imshow(Image.open(Sorted.dataPath+sortedLoc[1][inlier_indexes[2]]))
        axb3.imshow(Image.open(Sorted.dataPath+sortedLoc[1][inlier_indexes[4]]))
        axb4.imshow(Image.open(Sorted.dataPath+sortedLoc[1][inlier_indexes[-1]]))
        # axa2.imshow(cv2.cvtColor((cv2.imread(Sorted.dataPath+sortedLoc[1][i]) - cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB))
        axc1.imshow(cv2.cvtColor((cv2.imread(Sorted.dataPath+sortedLoc[1][inlier_indexes[0]]) - cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB))
        axc2.imshow(cv2.cvtColor((cv2.imread(Sorted.dataPath+sortedLoc[1][inlier_indexes[2]]) - cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB))
        axc3.imshow(cv2.cvtColor((cv2.imread(Sorted.dataPath+sortedLoc[1][inlier_indexes[4]]) - cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB))
        axc4.imshow(cv2.cvtColor((cv2.imread(Sorted.dataPath+sortedLoc[1][inlier_indexes[-1]]) - cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB))

        #ImageChannelSum(cv2.cvtColor((cv2.imread(Sorted.dataPath+sortedLoc[1][inlier_indexes[0]]) - cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB),axc1U)
        #ImageChannelSum(cv2.cvtColor((cv2.imread(Sorted.dataPath+sortedLoc[1][inlier_indexes[2]]) - cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB), axc2U)
        #ImageChannelSum(cv2.cvtColor((cv2.imread(Sorted.dataPath+sortedLoc[1][inlier_indexes[4]]) - cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB), axc3U)
        #ImageChannelSum(cv2.cvtColor((cv2.imread(Sorted.dataPath+sortedLoc[1][inlier_indexes[-1]]) - cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB), axc4U)

        #diffc1U = ImageChops.difference(Image.open(Sorted.dataPath+sortedLoc[1][inlier_indexes[0]]), Image.open(Sorted.dataPath+referenceImage))
        #axc1U.set_title(np.array(diffc1U).sum())

        #diffc2U = ImageChops.difference(Image.open(Sorted.dataPath+sortedLoc[1][inlier_indexes[2]]), Image.open(Sorted.dataPath+referenceImage))
        #axc2U.set_title(np.array(diffc2U).sum())
        #diffc3U = ImageChops.difference(Image.open(Sorted.dataPath+sortedLoc[1][inlier_indexes[4]]), Image.open(Sorted.dataPath+referenceImage))
        #axc3U.set_title(np.array(diffc3U).sum())
        #diffc4U = ImageChops.difference(Image.open(Sorted.dataPath+sortedLoc[1][inlier_indexes[-1]]), Image.open(Sorted.dataPath+referenceImage))
        #axc4U.set_title(np.array(diffc4U).sum())


        axb1.get_xaxis().set_visible(False)
        axb1.get_yaxis().set_visible(False)
        axb1.patch.set_linewidth(4)
        axb1.patch.set_edgecolor('#E0BD24')
        axb2.get_xaxis().set_visible(False)
        axb2.get_yaxis().set_visible(False)
        axb2.patch.set_linewidth(4)
        axb2.patch.set_edgecolor('#E0BD24')
        axb3.get_xaxis().set_visible(False)
        axb3.get_yaxis().set_visible(False)
        axb3.patch.set_linewidth(4)
        axb3.patch.set_edgecolor('#E0BD24')
        axb4.get_xaxis().set_visible(False)
        axb4.get_yaxis().set_visible(False)
        axb4.patch.set_linewidth(4)
        axb4.patch.set_edgecolor('#E0BD24')

        axc1.get_xaxis().set_visible(False)
        axc1.get_yaxis().set_visible(False)
        axc1.patch.set_linewidth(4)
        axc1.patch.set_edgecolor('#E0BD24')
        axc2.get_xaxis().set_visible(False)
        axc2.get_yaxis().set_visible(False)
        axc2.patch.set_linewidth(4)
        axc2.patch.set_edgecolor('#E0BD24')
        axc3.get_xaxis().set_visible(False)
        axc3.get_yaxis().set_visible(False)
        axc3.patch.set_linewidth(4)
        axc3.patch.set_edgecolor('#E0BD24')
        axc4.get_xaxis().set_visible(False)
        axc4.get_yaxis().set_visible(False)
        axc4.patch.set_linewidth(4)
        axc4.patch.set_edgecolor('#E0BD24')

    fig.suptitle(f"Location {location}", y=0.97)
    inlierY = axc3.get_ylim()[1]
    print(inlierY)
    #fig.text(0.45, abs(inlierY), "Non outliers", ha='center', va='top', fontsize=8,c="#E0BD24", weight='bold') # 0.26
    axb2.set_title("Non outliers", ha='center', va='top', fontsize=8,c="#E0BD24", weight='bold', y=1.2)
    #fig.text(0.7, 0.59, "Comparison \n Minus \n Reference", ha='center', va='top', fontsize=8)
    #fig.subplots_adjust(wspace=0.00001)
    plt.savefig("C:/Users/frogl/Downloads/CurrentMinusREF"+str(location)+"_1-6e7_"+".png", bbox_inches='tight', dpi=500)
    plt.show()


"""imagediff = cv2.imread(dataPath+SortedLoc2[1][14]) - cv2.imread(dataPath+loc2_refImage)
plt.imshow(imagediff)
plt.show()
imagediff = cv2.imread(dataPath+SortedLoc2[1][155]) - cv2.imread(dataPath+loc2_refImage)
plt.imshow(imagediff)
plt.show()
imagediff = cv2.imread(dataPath+SortedLoc2[1][257]) - cv2.imread(dataPath+loc2_refImage)
plt.imshow(imagediff)
plt.show()"""