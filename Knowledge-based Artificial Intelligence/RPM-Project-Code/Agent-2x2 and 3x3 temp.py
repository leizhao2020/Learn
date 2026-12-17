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
        
        # Reference: https://github.com/teldridge11/RPM-AI-Agent
                
        answer = -1
        def Root_mean_square_diff(image1,image2):
            
            histogram = ImageChops.difference(image1, image2).histogram()
            sum_of_histogram = sum(value*(idx**2) for idx, value in enumerate(histogram))
            diff = (sum_of_histogram/float(image1.size[0]*image2.size[1])) ** 0.5
        
            return diff
        
        def black_white_ratio(image):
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
        
        problem_files = []
        problem_potential_files = ['A.png', 'B.png', 'C.png', 'D.png', 'E.png', 'F.png', 'G.png', 'H.png']
        for figureName in problem.figures:
            thisFigure = problem.figures[figureName]
            fileName = thisFigure.visualFilename
            if fileName[-5:] in problem_potential_files:
                problem_files.append(thisFigure)
        
        answer_files = []
        answer_potential_files = ['1.png', '2.png', '3.png', '4.png', '5.png', '6.png', '7.png', '8.png']
        for figureName in problem.figures:
            thisFigure = problem.figures[figureName]
            fileName = thisFigure.visualFilename
            if fileName[-5:] in answer_potential_files:
                answer_files.append(thisFigure)

### 2x2 problems        
        if len(problem_files)==3:
        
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
                         
           
            
            # #For A=B
            
            # if diff1<965 and diff2>=965:
            #     for file in answer_files:
            #         fileName = file.visualFilename
            #         fileImage = Image.open(fileName)
                      
            #         diff = Root_mean_square_diff(problem_images[2],fileImage)
            #         if diff < 965:
            #             answer = fileName[-5]
            #     return int(answer)
                         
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
            
            
            
            #XOR
            bw_xor_AC = bw_xor(problem_images[0],problem_images[2])
            bw_xor_AB = bw_xor(problem_images[0],problem_images[1])
            # invert_bw_xor_AC= cv.bitwise_not(bw_xor_AC)
            # invert_bw_xor_AB= cv.bitwise_not(bw_xor_AB)
            
            for file in answer_files:
                fileName = file.visualFilename
                fileImage = Image.open(fileName)
                     
                # bw_xor_B = bw_xor(problem_images[1],fileImage)
                bw_xor_C = bw_xor(problem_images[2],fileImage)
                    
                # if mse(bw_xor_AC, bw_xor_B) < 2000:
                #     answer = fileName[-5]
                #     return int(answer)
                if mse(bw_xor_AB, bw_xor_C) < 200:
                    answer = fileName[-5]
                    return int(answer)
            for file in answer_files:
                fileName = file.visualFilename
                fileImage = Image.open(fileName)
                     
                bw_xor_B = bw_xor(problem_images[1],fileImage)
                # bw_xor_C = bw_xor(problem_images[2],fileImage)
                    
                if mse(bw_xor_AC, bw_xor_B) < 2000:
                    answer = fileName[-5]
                    return int(answer)
                # if mse(bw_xor_AB, bw_xor_C) < 100:
                #     answer = fileName[-5]
                #     return int(answer)
            # black white ratio
            bw_ratio_A=black_white_ratio(problem_images[0])
            bw_ratio_B=black_white_ratio(problem_images[1])
            bw_ratio_C=black_white_ratio(problem_images[2])
            
            if abs(bw_ratio_A-bw_ratio_C) < 0.1:
                for file in answer_files:
                    fileName = file.visualFilename
                    fileImage = Image.open(fileName)
                      
                    bw_ratio = black_white_ratio(fileImage)
                    if abs(bw_ratio-bw_ratio_B) < 0.1:
                        answer = fileName[-5]
                return int(answer)
            
            if abs(bw_ratio_A-bw_ratio_B) < 0.1:
                for file in answer_files:
                    fileName = file.visualFilename
                    fileImage = Image.open(fileName)
                      
                    bw_ratio = black_white_ratio(fileImage)
                    if abs(bw_ratio-bw_ratio_C) < 0.1:
                        answer = fileName[-5]
                return int(answer)
            
            #Rotation
            rotate90_A=problem_images[0].transpose(Image.ROTATE_90)
            rotate90_B=problem_images[1].transpose(Image.ROTATE_90)
            # rotate180_A=problem_images[0].transpose(Image.ROTATE_180)
            rotate270_A=problem_images[0].transpose(Image.ROTATE_270)
            rotate270_B=problem_images[1].transpose(Image.ROTATE_270)
            if Root_mean_square_diff(rotate90_A,problem_images[2])<965:
                for file in answer_files:
                    fileName = file.visualFilename
                    fileImage = Image.open(fileName)
                    # bw_ratio = abs(black_white_ratio(problem_images[2])-black_white_ratio(rotate90_A))   
                    diff = Root_mean_square_diff(rotate90_B, fileImage)
                    if diff < 965:
                        answer = fileName[-5]
                return int(answer)
            if Root_mean_square_diff(rotate270_A,problem_images[2])<965:
                for file in answer_files:
                    fileName = file.visualFilename
                    fileImage = Image.open(fileName)
                    # bw_ratio = abs(black_white_ratio(problem_images[2])-black_white_ratio(rotate270_A))  
                    diff = Root_mean_square_diff(rotate270_B, fileImage)
                    if diff < 965:
                        answer = fileName[-5]
                return int(answer)
            
            else:
                 return -1

### 3x3 problems                        
        else:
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
            # #For C=E=G
            # diff1 = Root_mean_square_diff(problem_images[2],problem_images[4])
            # diff2 = Root_mean_square_diff(problem_images[2],problem_images[6])
            
            # if diff1<965 and diff2<965:
                
            #     for file in answer_files:
            #         fileName = file.visualFilename
            #         fileImage = Image.open(fileName)
                    
            #         diff = Root_mean_square_diff(problem_images[0],fileImage)
            #         if diff < 965:
            #             answer = fileName[-5]
            #     return int(answer)
            
            #black pixels number
            bpix_A=np.sum(problem_images[0] == 0)
            bpix_B=np.sum(problem_images[1] == 0)
            bpix_C=np.sum(problem_images[2] == 0)
            bpix_G=np.sum(problem_images[6] == 0)
            bpix_H=np.sum(problem_images[7] == 0)
            if (bpix_C - (bpix_A + bpix_B)) <= 50:
                for file in answer_files:
                    fileName = file.visualFilename
                    fileImage = Image.open(fileName)
                    
                    bpix = np.sum(fileImage == 0)
                    if (bpix - (bpix_G + bpix_H)) <= 50:
                        answer = fileName[-5]
                return int(answer)          
            #XOR
            bw_xor_AB = bw_xor(problem_images[0],problem_images[1])
            bw_xor_GH = bw_xor(problem_images[6],problem_images[7])
            
            diff1 = mse(bw_xor_AB, problem_images[2])
            
            if diff1 < 200:
                for file in answer_files:
                    fileName = file.visualFilename
                    fileImage = Image.open(fileName)
                         
                    
                    if mse(bw_xor_GH, fileImage) < 200:
                        answer = fileName[-5]
                        return int(answer)
            
                
            
            
            else:
                 return -1
            
              


        