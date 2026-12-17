# -*- coding: utf-8 -*-
"""
Created on Tue Mar 16 09:48:32 2021

@author: zhaoz
"""

import numpy as np
from PIL import Image, ImageOps
from PIL import ImageChops
import cv2 as cv
import os

def Root_mean_square_diff(image1,image2):
        
    histogram = ImageChops.difference(image1, image2).histogram()
    sum_of_histogram = sum(value*(idx**2) for idx, value in enumerate(histogram))
    diff = (sum_of_histogram/float(image1.size[0]*image2.size[1])) ** 0.5
        
    return diff

def black_pixels(image):
            
    black = sum(x!=(255, 255, 255) for x in image.getdata())
    return black

def black_white_ratio(image):               		# # Reference: https://github.com/teldridge11/RPM-AI-Agent
    pixels = image.getdata()
    nwhite = 0
    for pixel in pixels:
        if pixel != (255, 255, 255, 255):
            nwhite += 1
        n = len(pixels)
    return nwhite / float(n)

patha='D:\Python\RPM-Project-Code\Problems\Basic Problems C\Basic Problem C-03\G.png'
pathb='D:\Python\RPM-Project-Code\Problems\Basic Problems C\Basic Problem C-03\H.png'
pathc='D:\Python\RPM-Project-Code\Problems\Basic Problems C\Basic Problem C-03\C.png'
path1='D:\\Python\\RPM-Project-Code\\Problems\\Basic Problems C\\Basic Problem C-03\\4.png'
path2='D:\\Python\\RPM-Project-Code\\Problems\\Basic Problems C\\Basic Problem C-03\\8.png'


imgA=Image.open(patha)
grayA=ImageOps.grayscale(imgA)
imgD=Image.open(pathb)
grayD=ImageOps.grayscale(imgD)

imgE=Image.open(pathc) 
grayE=ImageOps.grayscale(imgE)

img3=Image.open(path1)


img4=Image.open(path2)


x=Root_mean_square_diff(imgE, imgA)

# y=abs(black_pixels(imgA)+black_pixels(imgD)-bpix)

print(black_white_ratio(imgA),black_white_ratio(imgD),black_white_ratio(img3), black_white_ratio(img4))
# path = os.fsencode('D:\Python\RPM-Project-Code\Problems\Basic Problems C\Basic Problem C-10')


# for f in os.listdir(path):
#     filename=os.fsdecode(f)
#     if filename.endswith(".png"):
#         print(f)


# path = 'D:\\Python\\RPM-Project-Code\\Problems\\Basic Problems D\\Basic Problem D-02\\5.png'
# for f in os.listdir(path):
#     if f.endswith(".png"):
#         print(f)





# imgA=Image.open(patha)
# grayA=ImageOps.grayscale(imgA)
# imgB=Image.open(pathb)
# grayB=ImageOps.grayscale(imgB)
# flip_B=grayB.transpose(Image.FLIP_LEFT_RIGHT)

# imgC=Image.open(pathc) 
# grayC=ImageOps.grayscale(imgC)

# img1=Image.open(path1)
# gray1=ImageOps.grayscale(img1)

# img5=Image.open(path5)
# gray5=ImageOps.grayscale(img5)
# imgH=Image.open(pathh)

# img1=Image.open(path) 




# xor_AB = ImageChops.logical_xor(imgA, imgB)
# diff_temp = ImageChops.logical_not


# xor_GH = ImageChops.logical_xor(imgH, imgG)
# bpixGH=black_pixels(xor_GH)
# xor_HX = ImageChops.logical_xor(imgH, img1)
# bpixHX=black_pixels(xor_HX)


# xor_AB.show()
# xor_BC.show()
# imgB.show()
# img = image1.resize((int(image1.size[0]/2), int(image1.size[1]/2)))
# image = np.array(img,dtype=np.uint8)


# xor_AB=cv.bitwise_xor(imgA,imgB)
# xor_GH=cv.bitwise_xor(imgG,imgH)

# number_of_black_pix = sum(x!=(255, 255, 255, 255) for x in imgC.getdata())

# flip_A=imgA.transpose(Image.FLIP_LEFT_RIGHT)

# flip_G=imgG.transpose(Image.FLIP_LEFT_RIGHT)

# diff1=Root_mean_square_diff(flip_A, imgC)
# # diff2=Root_mean_square_diff(flip_G, img)
# print(diff1)
# print('Number of black pixels:', number_of_black_pix)