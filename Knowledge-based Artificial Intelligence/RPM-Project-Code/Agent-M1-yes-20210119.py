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
        
        for i in range(len(problem_images)-1):
            diff = ImageChops.difference(problem_images[i], problem_images[i+1])
            if diff.getbbox():
                problem_equal = False
                
            else:
                problem_equal = True
        

        if problem_equal:
            for file in answer_files:
                fileName = file.visualFilename
                fileImage = Image.open(fileName)
                histogram = ImageChops.difference(problem_images[0], fileImage).histogram()
                sum_of_histogram = sum(value*(idx**2) for idx, value in enumerate(histogram))
                diff = (sum_of_histogram/float(problem_images[0].size[0]*fileImage.size[1])) ** 0.5
                if diff < 965:
                    answer = fileName[-5]
                    return int(answer)
                    break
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
              


        