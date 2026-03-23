import Checking_sorteddata_findPatterns as Sorted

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


def plot_ImageDiff(location:int):
    import matplotlib.pyplot as plt
    from matplotlib.gridspec import GridSpec
    from PIL import Image
    import cv2
    
    sortedLoc, referenceImage, outlier_indexes, inlier_indexes = get_sorted(location)
    k = len(outlier_indexes)+1
    fig = plt.figure(figsize=(8, k+3)) # w, h
    gs = GridSpec(k+2,4, figure=fig, height_ratios=[1]+[1]*(k-1)+[0.5, 0.5])
    # 22
    ax = fig.add_subplot(gs[0,:])
    ax.imshow(Image.open(Sorted.dataPath+referenceImage))
    ax.get_xaxis().set_visible(False)
    ax.get_yaxis().set_visible(False)
    ax.patch.set_linewidth(4)
    ax.patch.set_edgecolor('#0A5AFA')
    ax.set_title("Reference Image", fontsize=8, c="#0A5AFA")

    for idx, i in enumerate(outlier_indexes):
        #print(i)
        ax1 = fig.add_subplot(gs[idx+1,:2])#(k, 2, idx+1)
        ax2 = fig.add_subplot(gs[idx+1,2:])#(k, 2, idx+2)
        ax3 = fig.add_subplot(gs[-1, 0])
        ax4 = fig.add_subplot(gs[-1, 1])
        ax5 = fig.add_subplot(gs[-1, 2])
        ax6 = fig.add_subplot(gs[-1, -1])
        ax1.imshow(Image.open(Sorted.dataPath+sortedLoc[1][i]))
        ax2.imshow(cv2.cvtColor((cv2.imread(Sorted.dataPath+sortedLoc[1][i]) - cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB))
        
        #ax2.imshow(cv2.cvtColor((cv2.imread(Sorted.dataPath+referenceImage)), cv2.COLOR_BGR2RGB) - cv2.imread(Sorted.dataPath+sortedLoc[1][i]))
        ax1.get_xaxis().set_visible(False)
        ax1.get_yaxis().set_visible(False)
        ax2.get_xaxis().set_visible(False)
        ax2.get_yaxis().set_visible(False)


        if idx ==0: 
            ax1.set_title("Comparison Image", ha='center', va='top', fontsize=8, y=1.07, c = "#FA0A5A")
            ax2.set_title("Comparison Minus Reference", ha='center', va='top', fontsize=8, y=1.07, c="#60099A")
        ax1.patch.set_linewidth(4)
        ax1.patch.set_edgecolor('#FA0A5A')
        ax2.patch.set_linewidth(4)
        ax2.patch.set_edgecolor('#60099A')

        # inlier images
        #for kdx, k in enumerate(inlier_indexes):
        ax3.imshow(Image.open(Sorted.dataPath+sortedLoc[1][inlier_indexes[0]]))
        ax4.imshow(Image.open(Sorted.dataPath+sortedLoc[1][inlier_indexes[2]]))
        ax5.imshow(Image.open(Sorted.dataPath+sortedLoc[1][inlier_indexes[4]]))
        ax6.imshow(Image.open(Sorted.dataPath+sortedLoc[1][inlier_indexes[-1]]))

        ax3.get_xaxis().set_visible(False)
        ax3.get_yaxis().set_visible(False)
        ax3.patch.set_linewidth(4)
        ax3.patch.set_edgecolor('#E0BD24')
        ax4.get_xaxis().set_visible(False)
        ax4.get_yaxis().set_visible(False)
        ax4.patch.set_linewidth(4)
        ax4.patch.set_edgecolor('#E0BD24')
        ax5.get_xaxis().set_visible(False)
        ax5.get_yaxis().set_visible(False)
        ax5.patch.set_linewidth(4)
        ax5.patch.set_edgecolor('#E0BD24')
        ax6.get_xaxis().set_visible(False)
        ax6.get_yaxis().set_visible(False)
        ax6.patch.set_linewidth(4)
        ax6.patch.set_edgecolor('#E0BD24')
    fig.suptitle(f"Location {location}", y=0.95)
    fig.text(0.45, 0.26, "Non outliers", ha='center', va='top', fontsize=8,c="#E0BD24", weight='bold')
    #fig.text(0.7, 0.59, "Comparison \n Minus \n Reference", ha='center', va='top', fontsize=8)
    fig.subplots_adjust(wspace=0.00001)
    plt.savefig("C:/Users/frogl/Downloads/CurrentMinusREF"+str(location)+"_1-6e7_"+".png", bbox_inches='tight', dpi=500)
    plt.show()

plot_ImageDiff(1)# location:int,  dataPath:str, referenceImage)
#plot_ImageDiff(2)
plot_ImageDiff(3)
#plot_ImageDiff(4)
#plot_ImageDiff(5)
plot_ImageDiff(7)
#plot_ImageDiff(8)
#plot_ImageDiff(9)
plot_ImageDiff(10)
plot_ImageDiff(11)
"""imagediff = cv2.imread(dataPath+SortedLoc2[1][14]) - cv2.imread(dataPath+loc2_refImage)
plt.imshow(imagediff)
plt.show()
imagediff = cv2.imread(dataPath+SortedLoc2[1][155]) - cv2.imread(dataPath+loc2_refImage)
plt.imshow(imagediff)
plt.show()
imagediff = cv2.imread(dataPath+SortedLoc2[1][257]) - cv2.imread(dataPath+loc2_refImage)
plt.imshow(imagediff)
plt.show()"""