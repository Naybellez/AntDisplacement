import pandas as pd
import matplotlib.pyplot as plt
import cv2
import os
import numpy as np

"""
def find_points(image, text = ""):
    #copy image so that original is not affected.
    my_image_wtext = image.copy()
    coord_list = []
    # add text to image 
    BLACK = (255,255,255)
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_size = 1.1
    font_color = BLACK
    font_thickness = 2
    #text
    x,y = 50,700
    cv2.putText(my_image_wtext, text+". Press space to continue", (x,y), font, font_size, font_color, font_thickness, cv2.LINE_AA)
    cv2.putText(my_image_wtext, "Press backspace to refresh", (x,y+50), font, font_size, font_color, font_thickness, cv2.LINE_AA)
    #make image variable for after text has been added
    my_image_wdots = my_image_wtext.copy()
 
    def click_event(event, x, y, flags, params):
        #make a global variable
        global coord
        if event == cv2.EVENT_LBUTTONDOWN:
            print("Coordinates: ", x, y)
            coord = (x, y)
            coord_list.append(coord)
            # put coordinates as text on the image
            cv2.putText(my_image_wdots, f'({x},{y})',(x,y),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2) # 1 is fontScale
            
            # draw point on the image
            #3 is radius
            cv2.circle(my_image_wdots, (x,y),3, (0,255,255), -1)        

    while True:
        cv2.imshow("my_image_window", my_image_wdots)
        cv2.setMouseCallback("my_image_window", click_event)
        key = cv2.waitKey(1)  # Wait for a key event with a 1ms delay
        if key == 8: #check if the backspace has been pressed
        #reset the coords list and the image
            my_image_wdots = my_image_wtext.copy()
            coord_list = []
        if key == 32:  # Check if the pressed key is the Escape key (27 is the ASCII code for Escape)
            break
    cv2.destroyAllWindows()
    return coord_list
"""
coord_list = []
def click_event(event, x, y, flags, params):
        #make a global variable
        global coord
        if event == cv2.EVENT_LBUTTONDOWN:
            print("Coordinates: ", x, y)
            coord = (x, y)
            coord_list.append(coord)
            # put coordinates as text on the image
            cv2.putText(my_image_wdots, f'({x},{y})',(x,y),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2) # 1 is fontScale
            
            # draw point on the image
            #3 is radius
            cv2.circle(my_image_wdots, (x,y),3, (0,255,255), -1)  


image = cv2.imread("testA_ant1_image.jpg")
text = ""
my_image_wtext = image.copy()
BLACK = (255,255,255)
font = cv2.FONT_HERSHEY_SIMPLEX
font_size = 1.1
font_color = BLACK
font_thickness = 2
#text
x,y = 50,700
cv2.putText(my_image_wtext, text+". Press space to continue", (x,y), font, font_size, font_color, font_thickness, cv2.LINE_AA)
cv2.putText(my_image_wtext, "Press backspace to refresh", (x,y+50), font, font_size, font_color, font_thickness, cv2.LINE_AA)
#make image variable for after text has been added
my_image_wdots = my_image_wtext.copy()

while True:
        cv2.imshow("my_image_window", my_image_wdots)
        cv2.setMouseCallback("my_image_window", click_event)
        key = cv2.waitKey(1)  # Wait for a key event with a 1ms delay
        if key == 8: #check if the backspace has been pressed
        #reset the coords list and the image
            my_image_wdots = my_image_wtext.copy()
            coord_list = []
        if key == 32:  # Check if the pressed key is the Escape key (27 is the ASCII code for Escape)
            break
cv2.destroyAllWindows()