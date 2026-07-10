from ImageDiffFuncs import plot_ImageDiff


plot_ImageDiff(1)# location:int,  dataPath:str, referenceImage)
plot_ImageDiff(3)
plot_ImageDiff(7)
plot_ImageDiff(10)
plot_ImageDiff(11)

# Below: None with ridf vals >= 1.6e^7
##plot_ImageDiff(2)
##plot_ImageDiff(4)
##plot_ImageDiff(5)
##plot_ImageDiff(8)
##plot_ImageDiff(9)


# Added +1 to the i index. first image of sorted list used a reference for idf. and not included in ridf results.
# ie. no ref to ref idf calcuation
# This makes it clear that most of the images that created the largest ridf minima are ones where there is a leaf
# covering most of the image, or leaf and upsidedown etc. 
# ie large close features blocking almost all the view. very understnadable these are difference to the reference.

# next - now that this is done, do i remove the bar plots from the images?
# do i keep the ridf minima values reported on the plot ?   or remove for cleaner plots?

