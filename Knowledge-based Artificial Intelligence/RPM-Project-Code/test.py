# -*- coding: utf-8 -*-
"""
Created on Wed Feb 17 09:48:41 2021

@author: zhaoz
"""
# import the necessary packages
# from skimage.measure import structural_similarity as ssim
# import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from PIL import ImageChops
import cv2 as cv
import os
import math

# def mse(imageA, imageB):
#     # the 'Mean Squared Error' between the two images is the
#     # sum of the squared difference between the two images;
#     # NOTE: the two images must have the same dimension
#     err = np.sum((imageA.astype("float") - imageB.astype("float")) ** 2)
#     err /= float(imageA.shape[0] * imageA.shape[1])
#     img1 = np.array(imageA,dtype=np.int)
#     img2 = np.array(imageB,dtype=np.int)
#     diff = np.mean((img1-img2) ** 2)
#     # return the MSE, the lower the error, the more "similar"
#     # the two images are
#     return err
def mse(image1,image2):
        
            
    img1 = np.array(image1,dtype=np.int)
    img2 = np.array(image2,dtype=np.int)
    im1 = cv.cvtColor(np.float32(img1), cv.COLOR_BGR2GRAY)
    im2 = cv.cvtColor(np.float32(img2), cv.COLOR_BGR2GRAY)
    diff = np.mean((im1-im2) ** 2)    #np.dot()
            # diff = np.square(np.subtract(img1,img2)).mean()
    return diff


def bw_xor(image1, image2):
    img1 = np.array(image1,dtype=np.int)
    img2 = np.array(image2,dtype=np.int)
    diff_temp = cv.bitwise_xor(img1,img2)
    diff = cv.bitwise_not(diff_temp)
    return diff
def bw_and(image1, image2):
    img1 = np.array(image1,dtype=np.int)
    img2 = np.array(image2,dtype=np.int)
    diff = cv.bitwise_and(img1,img2)
    return diff
def bw_or(image1, image2):
    img1 = np.array(image1,dtype=np.int)
    img2 = np.array(image2,dtype=np.int)
    diff = cv.bitwise_or(img1,img2)
    return diff
# def compare_images(imageA, imageB, title):
#     # compute the mean squared error and structural similarity
#     # index for the images
#     m = mse(imageA, imageB)
#     s = ssim(imageA, imageB)
#     # setup the figure
#     fig = plt.figure(title)
#     plt.suptitle("MSE: %.2f, SSIM: %.2f" % (m, s))
#     # show first image
#     ax = fig.add_subplot(1, 2, 1)
#     plt.imshow(imageA, cmap = plt.cm.gray)
#     plt.axis("off")
#     # show the second image
#     ax = fig.add_subplot(1, 2, 2)
#     plt.imshow(imageB, cmap = plt.cm.gray)
#     plt.axis("off")
#     # show the images
#     plt.show()

# def black_white_ratio(image):
#     pixels = image.getdata()
#     nwhite = 0
#     for pixel in pixels:
#         if pixel == (0, 0, 0, 0):
#             nwhite += 1
#     n = len(pixels)
#     return nwhite / float(n)
# def black_pixel_distance(image,metric):
        
#     pixels = image.load()
#     distances = []
#     for i in range(0,image.size[0]):
#         for j in range(0,image.size[1]):
#             pixel = pixels[i,j]
#             # If a non-white pixel is reached, return it
#             if pixel != (255, 255, 255, 255):
#                 distances.append(j)
#                 break
#     if distances != []:
#         if metric == "min":
#             return min(distances)
#         elif metric == "max":
#             return max(distances)
#         elif metric == "avg":
#             return sum(distances) / len(distances)
#     else:
#         return 0
# def Root_mean_square_diff(image1,image2):
            
#     histogram = ImageChops.difference(image1, image2).histogram()
#     sum_of_histogram = sum(value*(idx**2) for idx, value in enumerate(histogram))
#     diff = (sum_of_histogram/float(image1.size[0]*image2.size[1])) ** 0.5
        
#     return diff

# def bw_xor(image1, image2):
#     img1 = np.array(image1,dtype=np.int)
#     img2 = np.array(image2,dtype=np.int)
#     diff = cv.bitwise_xor(img1,img2)
#     return diff


# path='D:\Python\RPM-Project-Code\Problems\Basic Problems C\Basic Problem C-02'
# path1='D:\Python\RPM-Project-Code\Problems\Basic Problems C\Basic Problem C-02\A.png'
# path2='D:\\Python\\RPM-Project-Code\\Problems\\Basic Problems C\\Basic Problem C-02\\6.png'
# imgA=Image.open(path1)
# img1=Image.open(path2)


# number_of_black_pix = np.sum(imgA == 0) 

# # sum(x==(0,0,0) for x in imgA.getdata())
# print('Number of black pixels:', number_of_black_pix)

# # for i in range(0,img1.size[0]):
# #     for j in range(0,img1.size[1]):
# #         pixels=img1[i,j]
        
# # print(pixels)
# result = ImageChops.logical_xor(img1,img2)

# # x1=black_1pixel_distance(img1, 'max')
# # x2=black_pixel_distance(img2, 'max')

# print(result)

######## opencv is below
# all_images=[]
# problem_images=[]
# answer_images=[]
# for j in os.listdir(path):
#     if j.endswith('.png'):
#         i=cv.imread(j)
        
#         all_images.append(i)

# path1='D:\Python\RPM-Project-Code\Problems\Basic Problems B\Basic Problem B-10\A.png'
# path2='D:\Python\RPM-Project-Code\Problems\Basic Problems B\Basic Problem B-10\C.png'

# print(os.listdir(path))
# def black_pixels(image):
#     black = sum(x!=(255, 255, 255, 255) for x in image.getdata())
#     return black
def black_pixels(image):
    black = sum(x!=(255, 255, 255, 255) for x in image.getdata())        
    
    return black
def DPR(image1,image2):
    dpr_image1 = np.sum(image1)/np.size(image1)
    dpr_image2 = np.sum(image2)/np.size(image2)
    return dpr_image1-dpr_image2

def IPR(image1, image2):
    img1 = np.array(image1,dtype=np.int)
    img2 = np.array(image2,dtype=np.int)
    OR_image = cv.bitwise_or(img1, img2)
    OR_image_pix = np.sum(OR_image)
    ipr = (OR_image_pix / np.sum(image1)) - (OR_image_pix / np.sum(image2))
    return ipr

imgA=cv.imread('D:\Python\RPM-Project-Code\Problems\Basic Problems C\\Basic Problem C-03\A.png')
imgB=cv.imread('D:\Python\RPM-Project-Code\Problems\Basic Problems C\\Basic Problem C-03\B.png')
imgC=cv.imread('D:\Python\RPM-Project-Code\Problems\Basic Problems C\\Basic Problem C-03\C.png')
# imgD=cv.imread('D:\Python\RPM-Project-Code\Problems\Basic Problems D\\Basic Problem E-05\D.png')
# imgE=cv.imread('D:\Python\RPM-Project-Code\Problems\Basic Problems D\\Basic Problem E-05\E.png')
# imgF=cv.imread('D:\Python\RPM-Project-Code\Problems\Basic Problems D\\Basic Problem E-05\F.png')
# imgG=cv.imread('D:\Python\RPM-Project-Code\Problems\Basic Problems D\\Basic Problem E-05\G.png')
# imgH=cv.imread('D:\Python\RPM-Project-Code\Problems\Basic Problems D\\Basic Problem E-05\H.png')



img1=cv.imread('D:\\Python\\RPM-Project-Code\\Problems\\Basic Problems C\\Basic Problem C-03\\1.png')
img2=cv.imread('D:\\Python\\RPM-Project-Code\\Problems\\Basic Problems C\\Basic Problem C-03\\2.png')
# img3=cv.imread('D:\\Python\\RPM-Project-Code\\Problems\\Basic Problems D\\Basic Problem D-05\\3.png')
# img4=cv.imread('D:\\Python\\RPM-Project-Code\\Problems\\Basic Problems D\\Basic Problem D-05\\4.png')
# img5=cv.imread('D:\\Python\\RPM-Project-Code\\Problems\\Basic Problems D\\Basic Problem D-05\\5.png')
# img6=cv.imread('D:\\Python\\RPM-Project-Code\\Problems\\Basic Problems D\\Basic Problem D-05\\6.png')
# img7=cv.imread('D:\\Python\\RPM-Project-Code\\Problems\\Basic Problems D\\Basic Problem D-05\\7.png')
# img8=cv.imread('D:\\Python\\RPM-Project-Code\\Problems\\Basic Problems D\\Basic Problem D-05\\8.png')

print(black_pixels(imgA),black_pixels(imgB),black_pixels(imgC))



xor_AD = bw_xor(imgA, imgB)
# or_AD = bw_or(imgA2, imgD2)
# and_AD = bw_and(imgA2, imgD2)
diff_xor_ADG = mse(xor_AD, imgC)
# diff_or_ADG = mse(or_AD, imgG2)
# diff_and_ADG = mse(and_AD, imgG2)
            
# # cv.imshow('A', and_AB)


# # print(diff_xor_ABC, diff_or_ABC, diff_and_ABC)
print(diff_xor_ADG)

# # print(diff_xor_ABC+diff_or_ABC+diff_and_ABC)
# print(diff_xor_ADG+diff_or_ADG+diff_and_ADG)






# imgA1=cv.cvtColor(imgA, cv.COLOR_BGR2GRAY)
# imgA2=cv.GaussianBlur(imgA1, (3,3), cv.BORDER_DEFAULT)
# # imgA3=cv.Canny(imgA2, 125, 175)
# # cv.imshow('A', imgA3)
# imgD1=cv.cvtColor(imgD, cv.COLOR_BGR2GRAY)
# imgD2=cv.GaussianBlur(imgD1, (3,3), cv.BORDER_DEFAULT)

# imgG1=cv.cvtColor(imgG, cv.COLOR_BGR2GRAY)
# imgG2=cv.GaussianBlur(imgG1, (3,3), cv.BORDER_DEFAULT)


# def black_pixel(img):
#     gray=cv.cvtColor(img, cv.COLOR_BGR2GRAY)
#     black_pix = cv.countNonZero(gray)
#     return black_pix
# xor_AB = bw_xor(imgA, imgB)
# or_AB = bw_or(imgA, imgB)
# and_AB = bw_and(imgA, imgB)
# diff_xor_ABC = mse(xor_AB, imgC)
# diff_or_ABC = mse(or_AB, imgC)
# diff_and_ABC = mse(and_AB, imgC)

# xor_GH = bw_xor(imgG,imgH)
# or_GH = bw_or(imgG,imgH)
# and_GH = bw_and(imgG,imgH)
            






# xor_AB=cv.bitwise_xor(imgA,imgB)
# xor_BC=cv.bitwise_xor(imgA,imgC)


# pix_AB=black_pixels(xor_AB)
# pix_BC=black_pixels(xor_BC)
# dpr_GH = DPR(imgG, imgH)
# ipr_GH = IPR(imgG, imgH)
# dpr_temp = DPR(img3, imgH)
# ipr_temp = IPR(img3, imgH)

# x = math.sqrt((dpr_GH - dpr_temp)**2 + (ipr_GH - ipr_temp)**2)
# print(x)

# pix_ABC=pix_AB/pix_BC
# # print(pix_ABC)

# xor_GH=cv.bitwise_xor(imgG,imgH)
# xor_HX=cv.bitwise_xor(imgG,img4)


# pix_GH=black_pixels(xor_GH)
# pix_HX=black_pixels(xor_HX)

# pix_GHX=pix_GH/pix_HX

# score=abs(pix_ABC-pix_GHX)

# print(score)
# cv.imshow('A',xor_HX)
 
# gray=cv.cvtColor(imgB, cv.COLOR_BGR2GRAY)
# number_of_black_pix = cv.countNonZero(gray)

# number_of_black_pix = sum(x!=(255, 255, 255, 255) for x in imgA.getdata())  
# print('Number of white pixels:', number_of_white_pix) 
# print('Number of black pixels:', number_of_black_pix)




# gray_A = cv.cvtColor(img4, cv.COLOR_BGR2GRAY)
# ret, thresh = cv.threshold(gray_A, 127, 255, 0)
# contours, hierarchy = cv.findContours(thresh, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)

# print(len(contours))

# cnt = contours[1]
# # img=cv.drawContours(img4, [cnt], 0, (0,255,0), 3)
# # # # img=cv.drawContours(imgA, contours, -1, (0,255,0), 3)
# area = cv.contourArea(cnt)
# # cv.imshow('A',img)
# print(area)






cv.waitKey(0)
cv.destroyAllWindows()
# xor_AB=cv.bitwise_xor(imgA,imgB)
# xor_ABC=cv.bitwise_xor(imgC,xor_AB)

# xor_DE=cv.bitwise_xor(imgD, imgE)
# xor_DEF=cv.bitwise_xor(xor_DE, imgF)

# xor_GH=cv.bitwise_xor(imgG, imgH)

# xor_answer=bw_xor(xor_GH, img1)
# # diff=mse(xor_ABC,xor_DEF)
# # # print(diff)