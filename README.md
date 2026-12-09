# Ant Displacement
Repository for files used in the And Displacement experiment. Also the code for Image Difference Functions applied  to the dataset for the dataset chapter.

The code for the ant displacement task expects pre-tracked ant paths in csv format. 
The AntTrack files are numbered s1-s6, this is the order to execute them.

s1 and s2 include ipynb files that call the functions in the corresponding py files. 
s1 converts the data into a single large csv file.
s2 computes path metrics such as mean walking speed and saves the data in a new csv file.
s3 is executed by running 's3_Create_AntTractFacet2.py' -> this creates a multifaceted plot of ant tracks.
s4 contains the code for the Rayleigh test, a statistical test for straightness.
s5 is a script to run a Chi Squared test on various metrics.
s6 is a ipynb file that creates split violin plots of metrics.

<img width="437" height="353" alt="image" src="https://github.com/user-attachments/assets/af56f606-9ca0-45db-a4c2-420758843780" />


This folder also contains the folder 'map'. This contains the code used to create a site map of the two experimental sites in Abbotts woods.
<img width="297" height="295" alt="image" src="https://github.com/user-attachments/assets/ef948e68-d5ff-4b88-8ed2-bcc36a615446" />


The code for the Image difference functions applied to the AntEye dataset are in the folder 'IDF'.
The AntEye dataset can be downloaded from Figshare: https://doi.org/10.6084/m9.figshare.30383653

file 'IDF_settings.py' contains variables relating to directory path which will need to be edited.
'blankIDF.py' contains the code to create the structure of the IDF multiplot but without plotting any data. 

Run 'IDF_multiplot2.ipynb' with data=False in the IDF_handler function to create new IDF data for images, you will need to specify the resolution of the images, default is 452 X 144.
The IDF_handler will go on to create the IDF multiplot.
Once IDF data is created, it is saved in pickle files which can be read in and used to create the multiplot - set data=True and provide a directory path when next using IDF_handler.
<img width="340" height="370" alt="image" src="https://github.com/user-attachments/assets/3086ccdc-e98b-4345-bb33-77cc6ede41ae" />
