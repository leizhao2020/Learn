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
        def Root_mean_square_diff(image1,image2):
        
            histogram = ImageChops.difference(image1, image2).histogram()
            sum_of_histogram = sum(value*(idx**2) for idx, value in enumerate(histogram))
            diff = (sum_of_histogram/float(image1.size[0]*image2.size[1])) ** 0.5
        
            return diff
        
        
        problem_files = []
        problem_potential_files = ['A.png', 'B.png', 'C.png']
        for figureName in problem.figures:
            thisFigure = problem.figures[figureName]
            fileName = thisFigure.visualFilename
            if fileName[-5:] in problem_potential_files:
                problem_files.append(thisFigure)
        
        answer_files = []
        answer_potential_files = ['1.png', '2.png', '3.png', '4.png', '5.png', '6.png']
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
        
        #For A=B=C
        diff1 = Root_mean_square_diff(problem_images[0],problem_images[1])
        diff2 = Root_mean_square_diff(problem_images[0],problem_images[2])
        
        if diff1<965 and diff2<965:
            
            for file in answer_files:
                fileName = file.visualFilename
                fileImage = Image.open(fileName)
                
                diff = Root_mean_square_diff(problem_images[1],fileImage)
                if diff < 965:
                    answer = fileName[-5]
            return int(answer)
                     
       
        
        #For A=B
        
        if diff1<965 and diff2>=965:
            for file in answer_files:
                fileName = file.visualFilename
                fileImage = Image.open(fileName)
                  
                diff = Root_mean_square_diff(problem_images[2],fileImage)
                if diff < 965:
                    answer = fileName[-5]
            return int(answer)
                     
        #For A=C
        if diff1>=965 and diff2<965:
            for file in answer_files:
                fileName = file.visualFilename
                fileImage = Image.open(fileName)
                  
                diff = Root_mean_square_diff(problem_images[1],fileImage)
                if diff < 965:
                    answer = fileName[-5]
            return int(answer)
       
        # y-axis flip, A to C
        flip_A=problem_images[0].transpose(Image.FLIP_TOP_BOTTOM)
        flip_B=problem_images[1].transpose(Image.FLIP_TOP_BOTTOM)
                   
        if Root_mean_square_diff(flip_A,problem_images[2])<965:
            for file in answer_files:
                fileName = file.visualFilename
                fileImage = Image.open(fileName)
                  
                diff = Root_mean_square_diff(flip_B, fileImage)
                if diff < 965:
                    answer = fileName[-5]
            return int(answer)
        
        # x-axis flip, A to B
        flip_A=problem_images[0].transpose(Image.FLIP_LEFT_RIGHT)
        flip_C=problem_images[2].transpose(Image.FLIP_LEFT_RIGHT)
                   
        if Root_mean_square_diff(flip_A,problem_images[1])<965:
            for file in answer_files:
                fileName = file.visualFilename
                fileImage = Image.open(fileName)
                  
                diff = Root_mean_square_diff(flip_C, fileImage)
                if diff < 965:
                    answer = fileName[-5]
            return int(answer)
        
        
        else:
             return -1
                        
    
     
                
        
        
        
        
        # letters = ['A', 'B', 'C']
        
        # problem_image_list = []
        
        # answer_image_list = []
        # problem_equal = 1
        
        # for figureName in problem.figures:
            
        #     thisFigure_image = Image.open(problem.figures[figureName].visualFilename)
        #     if problem.figures[figureName] in letters:
        #         problem_image_list.append(thisFigure_image)
        #     else: 
        #         answer_image_list.append(thisFigure_image)
                
        # 
              


        