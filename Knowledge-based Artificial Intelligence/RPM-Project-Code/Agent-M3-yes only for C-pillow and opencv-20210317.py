# Your Agent for solving Raven's Progressive Matrices. You MUST modify this file.
#
# You may also create and submit new files in addition to modifying this file.
#
# Make sure your file retains methods with the signatures:
# def __init__(self)
# def Solve(self,problem)
#
# These methods will be necessary for the project's main method to run.

# Install Pillow and uncomment this line to access image processing.
from PIL import Image
from PIL import ImageChops
import numpy as np
import cv2 as cv


class Agent:
    # The default constructor for your Agent. Make sure to execute any
    # processing necessary before your Agent starts solving problems here.
    #
    # Do not add any variables to this signature; they will not be used by
    # main().
    def __init__(self):
        pass

    # The primary method for solving incoming Raven's Progressive Matrices.
    # For each problem, your Agent's Solve() method will be called. At the
    # conclusion of Solve(), your Agent should return an int representing its
    # answer to the question: 1, 2, 3, 4, 5, or 6. Strings of these ints 
    # are also the Names of the individual RavensFigures, obtained through
    # RavensFigure.getName(). Return a negative number to skip a problem.
    #
    # Make sure to return your answer *as an integer* at the end of Solve().
    # Returning your answer as a string may cause your program to crash.
    
    
        
    
        
    def Solve(self,problem):
        
        answer = -1
        def Root_mean_square_diff(image1,image2):   # # Reference: https://github.com/teldridge11/RPM-AI-Agent
        
            histogram = ImageChops.difference(image1, image2).histogram()
            sum_of_histogram = sum(value*(idx**2) for idx, value in enumerate(histogram))
            diff = (sum_of_histogram/float(image1.size[0]*image2.size[1])) ** 0.5
        
            return diff
        
        def black_white_ratio(image):               # # Reference: https://github.com/teldridge11/RPM-AI-Agent
            pixels = image.getdata()
            nwhite = 0
            for pixel in pixels:
                if pixel == (255, 255, 255, 255):
                    nwhite += 1
            n = len(pixels)
            return nwhite / float(n) 
        
        def mse(image1,image2):
        
            
            img1 = np.array(image1,dtype=np.int)
            img2 = np.array(image2,dtype=np.int)
            diff = np.mean((img1-img2) ** 2)
            return diff
        
        def bw_xor(image1, image2):
            img1 = np.array(image1,dtype=np.int)
            img2 = np.array(image2,dtype=np.int)
            diff = cv.bitwise_xor(img1,img2)
            return diff
        def bw_and(image1, image2):
            img1 = np.array(image1,dtype=np.int)
            img2 = np.array(image2,dtype=np.int)
            diff = cv.bitwise_and(img1,img2)
            return diff
        
        def black_pixels(image):
            
            black = sum(x!=(255, 255, 255, 255) for x in image.getdata())
            return black
        
        def find_contours(image1):
            img = image1.resize((int(image1.size[0]/2), int(image1.size[1]/2)))
            image = np.array(img, dtype=np.uint8)   #uint8
            gray = cv.cvtColor(image, cv.COLOR_BGR2GRAY)
            ret, thresh = cv.threshold(gray, 127, 255, 0)
            contours, hierarchy = cv.findContours(thresh, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
            if len(contours) > 1:
                cnt = contours[1]
                area = cv.contourArea(cnt)
            else:
                area = 0
            return len(contours), area
        
        problem_files = []
        problem_potential_files = ['A.png', 'B.png', 'C.png', 'D.png', 'E.png', 'F.png', 'G.png', 'H.png']
        
        for figureName in problem.figures:
            thisFigure = problem.figures[figureName]
            fileName = thisFigure.visualFilename
            if fileName[-5:] in problem_potential_files:
                problem_files.append(thisFigure)
        
        answer_files = []
        answer_potential_files =  ['1.png', '2.png', '3.png', '4.png', '5.png', '6.png', '7.png', '8.png']
        for figureName in problem.figures:
            thisFigure = problem.figures[figureName]
            fileName = thisFigure.visualFilename
            if fileName[-5:] in answer_potential_files:
                answer_files.append(thisFigure)
        
        problem_images = []
        for file in problem_files:
            fileName = file.visualFilename
            fileImage = Image.open(fileName)
            problem_images.append(fileImage)
        
#3x3 problem    
        if len(problem_images)==8:
#For A=B=C
            diff1 = Root_mean_square_diff(problem_images[0],problem_images[1])
            diff2 = Root_mean_square_diff(problem_images[0],problem_images[2])
            
            if diff1<965 and diff2<965:
                
                for file in answer_files:
                    fileName = file.visualFilename
                    fileImage = Image.open(fileName)
                    
                    diff = Root_mean_square_diff(problem_images[6],fileImage)
                    if diff < 965:
                        answer = fileName[-5]
                return int(answer)
#For A=D=G
            diff1 = Root_mean_square_diff(problem_images[0],problem_images[3])
            diff2 = Root_mean_square_diff(problem_images[0],problem_images[6])
            
            if diff1<965 and diff2<965:
                
                for file in answer_files:
                    fileName = file.visualFilename
                    fileImage = Image.open(fileName)
                    
                    diff = Root_mean_square_diff(problem_images[2],fileImage)
                    if diff < 965:
                        answer = fileName[-5]
                return int(answer) 
            
# x-axis flip
            flip_A=problem_images[0].transpose(Image.FLIP_LEFT_RIGHT)
            flip_G=problem_images[6].transpose(Image.FLIP_LEFT_RIGHT)
                       
            if Root_mean_square_diff(flip_A,problem_images[2])<960:
                for file in answer_files:
                    fileName = file.visualFilename
                    fileImage = Image.open(fileName)
                      
                    diff = Root_mean_square_diff(flip_G, fileImage)
                    if diff < 965:
                        answer = fileName[-5]
                return int(answer)            
# y-axis flip
            flip_A=problem_images[0].transpose(Image.FLIP_TOP_BOTTOM)
            flip_C=problem_images[2].transpose(Image.FLIP_TOP_BOTTOM)
                       
            if Root_mean_square_diff(flip_A,problem_images[6])<960:
                for file in answer_files:
                    fileName = file.visualFilename
                    fileImage = Image.open(fileName)
                      
                    diff = Root_mean_square_diff(flip_C, fileImage)
                    if diff < 965:
                        answer = fileName[-5]
                return int(answer) 
            
            # contour_A, area_A = find_contours(problem_images[0])
            # contour_B, area_B = find_contours(problem_images[1])
            # contour_C, area_C = find_contours(problem_images[2])
            # contour_G, area_G = find_contours(problem_images[6])
            # contour_H, area_H = find_contours(problem_images[7])
            # if contour_A==contour_C==contour_B and area_C>area_B>area_A:
            #     for file in answer_files:
            #         fileName = file.visualFilename
            #         fileImage = Image.open(fileName)
                        
            #         contour, area = find_contours(fileImage)
            #         if contour==contour_H and area>area_H>area_G:
            #             answer = fileName[-5]
                
            #         return int(answer)
            
            score=[]
            for file in answer_files:
                fileName = file.visualFilename
                fileImage = Image.open(fileName)
                bpix = black_pixels(fileImage)
                
                score1=abs(black_pixels(problem_images[2])+black_pixels(problem_images[5])-bpix)
                score2=abs(black_pixels(problem_images[6])+black_pixels(problem_images[7])-bpix)
                score_temp=score1 + score2
                score.append(score_temp)    
                
            position=score.index(min(score))
            answer = answer_potential_files[position][-5]   
            return int(answer)    

        else:
            return -1

