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
import math
from RavensProblem import RavensProblem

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
    
    
        
    
        
    def Solve(self,problem):				# # Reference: https://github.com/teldridge11/RPM-AI-Agent
        
        answer = -1
        
        def Root_mean_square_diff(image1,image2):   	# # Reference: https://github.com/teldridge11/RPM-AI-Agent
        
            histogram = ImageChops.difference(image1, image2).histogram()
            sum_of_histogram = sum(value*(idx**2) for idx, value in enumerate(histogram))
            diff = (sum_of_histogram/float(image1.size[0]*image2.size[1])) ** 0.5
        
            return diff
        
        def black_white_ratio(image):               		# # Reference: https://github.com/teldridge11/RPM-AI-Agent
            pixels = image.getdata()
            nwhite = 0
            for pixel in pixels:
                if pixel != (255, 255, 255, 255):
                    nwhite += 1
            n = len(pixels)
            return nwhite / float(n) 
        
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
        
        def DPR(image1,image2):
            dpr_image1 = np.sum(image1)/np.size(image1)
            dpr_image2 = np.sum(image2)/np.size(image2)
            return dpr_image1-dpr_image2
        def IPR(image1, image2):
            img1 = np.array(image1,dtype=np.int)
            img2 = np.array(image2,dtype=np.int)
            OR_image = cv.bitwise_and(img1, img2)
            
            OR_image_pix = np.sum(OR_image)
            ipr = (OR_image_pix / np.sum(image1)) - (OR_image_pix / np.sum(image2))
            return ipr
        
        
        problem_files = []				# # Reference: https://github.com/teldridge11/RPM-AI-Agent
        problem_potential_files = ['A.png', 'B.png', 'C.png', 'D.png', 'E.png', 'F.png', 'G.png', 'H.png']
        
        for figureName in problem.figures:
            thisFigure = problem.figures[figureName]
            fileName = thisFigure.visualFilename
            if fileName[-5:] in problem_potential_files:
                problem_files.append(thisFigure)
        
        answer_files = []				# # Reference: https://github.com/teldridge11/RPM-AI-Agent
        answer_potential_files =  ['1.png', '2.png', '3.png', '4.png', '5.png', '6.png', '7.png', '8.png']
        for figureName in problem.figures:
            thisFigure = problem.figures[figureName]
            fileName = thisFigure.visualFilename
            if fileName[-5:] in answer_potential_files:
                answer_files.append(thisFigure)
        
        problem_images = []				# # Reference: https://github.com/teldridge11/RPM-AI-Agent
        for file in problem_files:
            fileName = file.visualFilename
            fileImage = Image.open(fileName)
            problem_images.append(fileImage)
        
#3x3 problem    
        if len(problem_images)==8:

# #For A=E=H

            diff1 = Root_mean_square_diff(problem_images[1],problem_images[5])
            diff2 = Root_mean_square_diff(problem_images[3],problem_images[7])
            diff3 = Root_mean_square_diff(problem_images[0],problem_images[4])
            score=[]
            if diff1<970 and diff2<970 and diff3<970:
                
                for file in answer_files:
                    fileName = file.visualFilename
                    fileImage = Image.open(fileName)

                    diff = Root_mean_square_diff(problem_images[0],fileImage)
                    score.append(diff)    
    
                position=score.index(min(score))
                answer = answer_potential_files[position][-5]
                return int(answer)            

#For A=B=C
            diff1 = Root_mean_square_diff(problem_images[0],problem_images[1])
            diff2 = Root_mean_square_diff(problem_images[0],problem_images[2])
            
            if diff1<970 and diff2<970:
                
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
            
            if diff1<970 and diff2<970:
                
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
           
            
            bp_ABC = abs(black_white_ratio(problem_images[0])+black_white_ratio(problem_images[1])-black_white_ratio(problem_images[2]))
            bp_ADE = abs(black_white_ratio(problem_images[0])+black_white_ratio(problem_images[3])-black_white_ratio(problem_images[6]))
            if bp_ABC < 0.01:
                score=[]
                for file in answer_files:
                    fileName = file.visualFilename
                    fileImage = Image.open(fileName)
                    bpix = black_white_ratio(fileImage)
                    # diff1 = abs(black_white_ratio(problem_images[6])+black_white_ratio(problem_images[7])-bpix)
                    # diff2 = abs(black_white_ratio(problem_images[2])+black_white_ratio(problem_images[5])-bpix)
                    # diff3 = abs(black_white_ratio(problem_images[0])+black_white_ratio(problem_images[4])-bpix)
                    # if diff1 < 0.01 or diff2 < 0.01 or diff3 < 0.01:
                    #     answer = fileName[-5]
                    # score1=abs(black_white_ratio(problem_images[2])+black_white_ratio(problem_images[5])-bpix)
                    score2=abs(black_white_ratio(problem_images[6])+black_white_ratio(problem_images[7])-bpix)
                    
                    score_temp = score2
                    score.append(score_temp)    
                position=score.index(min(score))
                answer = answer_potential_files[position][-5]   
                return int(answer)  
            if bp_ADE < 0.01:
                score=[]
                for file in answer_files:
                    fileName = file.visualFilename
                    fileImage = Image.open(fileName)
                    bpix = black_white_ratio(fileImage)
                    # diff1 = abs(black_white_ratio(problem_images[6])+black_white_ratio(problem_images[7])-bpix)
                    # diff2 = abs(black_white_ratio(problem_images[2])+black_white_ratio(problem_images[5])-bpix)
                    # diff3 = abs(black_white_ratio(problem_images[0])+black_white_ratio(problem_images[4])-bpix)
                    # if diff1 < 0.01 or diff2 < 0.01 or diff3 < 0.01:
                    #     answer = fileName[-5]
                    score1=abs(black_white_ratio(problem_images[2])+black_white_ratio(problem_images[5])-bpix)
                    # score2=abs(black_white_ratio(problem_images[6])+black_white_ratio(problem_images[7])-bpix)
                    
                    score_temp = score1
                    score.append(score_temp)    
                position=score.index(min(score))
                answer = answer_potential_files[position][-5]   
                return int(answer)
                
            xor_AB = bw_xor(problem_images[0], problem_images[1])
            or_AB = bw_or(problem_images[0], problem_images[1])
            and_AB = bw_and(problem_images[0], problem_images[1])
            diff_xor_ABC = mse(xor_AB, problem_images[2])
            diff_or_ABC = mse(or_AB, problem_images[2])
            diff_and_ABC = mse(and_AB, problem_images[2])

            xor_GH = bw_xor(problem_images[6], problem_images[7])
            or_GH = bw_or(problem_images[6], problem_images[7])
            and_GH = bw_and(problem_images[6], problem_images[7])
            
            xor_AD = bw_xor(problem_images[0], problem_images[3])
            or_AD = bw_or(problem_images[0], problem_images[3])
            and_AD = bw_and(problem_images[0], problem_images[3])
            diff_xor_ADG = mse(xor_AD, problem_images[6])
            diff_or_ADG = mse(or_AD, problem_images[6])
            diff_and_ADG = mse(and_AD, problem_images[6])
            
            xor_CF = bw_xor(problem_images[2], problem_images[5])
            or_CF = bw_or(problem_images[2], problem_images[5])
            and_CF = bw_and(problem_images[2], problem_images[5])
            
            score=[]
            if (diff_xor_ABC+diff_and_ABC+diff_or_ABC) < (diff_xor_ADG+diff_or_ADG+diff_and_ADG):
                
                if diff_xor_ABC < diff_or_ABC and diff_xor_ABC < diff_and_ABC:
                    for file in answer_files:
                        fileName = file.visualFilename
                        fileImage = Image.open(fileName)   
                        diff = mse(fileImage, xor_GH)
                        score.append(diff)
                    position=score.index(min(score))
                    answer = answer_potential_files[position][-5]   
                    return int(answer)
                if diff_or_ABC < diff_xor_ABC and diff_or_ABC < diff_and_ABC:
                    for file in answer_files:
                        fileName = file.visualFilename
                        fileImage = Image.open(fileName)    
                        diff = mse(fileImage, or_GH)
                        score.append(diff)
                    position=score.index(min(score))
                    answer = answer_potential_files[position][-5]   
                    return int(answer)
                if diff_and_ABC < diff_or_ABC and diff_and_ABC < diff_xor_ABC:
                    for file in answer_files:
                        fileName = file.visualFilename
                        fileImage = Image.open(fileName)   
                        diff = mse(fileImage, and_GH)
                        score.append(diff)
                    position=score.index(min(score))
                    answer = answer_potential_files[position][-5]   
                    return int(answer)
                
            if (diff_xor_ABC+diff_and_ABC+diff_or_ABC) > (diff_xor_ADG+diff_or_ADG+diff_and_ADG):            
            
                score=[]
                if diff_xor_ADG < diff_or_ADG and diff_xor_ADG < diff_and_ADG:
                    for file in answer_files:
                        fileName = file.visualFilename
                        fileImage = Image.open(fileName)   
                        diff = mse(fileImage, xor_CF)
                        score.append(diff)
                    position=score.index(min(score))
                    answer = answer_potential_files[position][-5]   
                    return int(answer)
                if diff_or_ADG < diff_xor_ADG and diff_or_ADG < diff_and_ADG:
                    for file in answer_files:
                        fileName = file.visualFilename
                        fileImage = Image.open(fileName)    
                        diff = mse(fileImage, or_CF)
                        score.append(diff)
                    position=score.index(min(score))
                    answer = answer_potential_files[position][-5]   
                    return int(answer)
                if diff_and_ADG < diff_or_ADG and diff_and_ADG < diff_xor_ADG:
                    for file in answer_files:
                        fileName = file.visualFilename
                        fileImage = Image.open(fileName)   
                        diff = mse(fileImage, and_CF)
                        score.append(diff)
                    position=score.index(min(score))
                    answer = answer_potential_files[position][-5]   
                    return int(answer)
        
           
            score=[]
            for file in answer_files:
                fileName = file.visualFilename
                fileImage = Image.open(fileName)
                bpix = black_pixels(fileImage)
                
                score1=abs(black_pixels(problem_images[2])+black_pixels(problem_images[5])-bpix)
                score2=abs(black_pixels(problem_images[6])+black_pixels(problem_images[7])-bpix)
                score3=abs(black_pixels(problem_images[0])+black_pixels(problem_images[4])-bpix)
                score_temp=score1 + score2 + score3
                score.append(score_temp)    
    
            position=score.index(min(score))
            answer = answer_potential_files[position][-5]   
            return int(answer)    
            
            # dpr_GH = DPR(problem_images[6], problem_images[7])
            # ipr_GH = IPR(problem_images[6], problem_images[7])
            # # dpr_temp = DPR(fileImage, problem_images[7])
            # # ipr_temp = IPR(fileImage, problem_images[7])
            # # # point1 = np.array((dpr_GH, ipr_GH))
            # # # point2 = np.array((dpr_temp, ipr_temp))
            # # # distance = np.sum(np.square(point1 - point2))
            # # distance = np.vectorize(math.sqrt((dpr_GH - dpr_temp)**2 + (ipr_GH - ipr_temp)**2))
            # score=[]
            # for file in answer_files:
            #     distance=0
            #     fileName = file.visualFilename
            #     fileImage = Image.open(fileName)
                
                
            #     dpr_temp = DPR(problem_images[7], fileImage)
            #     ipr_temp = IPR(problem_images[7], fileImage)
            #     distance = math.sqrt((dpr_GH - dpr_temp)**2 + (ipr_GH - ipr_temp)**2)
            #     score.append(distance)    
    
            # position=score.index(min(score))
            # answer = answer_potential_files[position][-5]   
            # return int(answer)    
            
            
            
            # black pixels number

            # if abs(black_pixels(problem_images[2])-black_pixels(problem_images[0])-black_pixels(problem_images[1]))<50:
               
            #     for file in answer_files:
            #         fileName = file.visualFilename
            #         fileImage = Image.open(fileName)
                        
            #         bpix = black_pixels(fileImage)
            #         if abs(black_pixels(problem_images[6])+black_pixels(problem_images[7])-bpix)<50:
            #             answer = fileName[-5]
            #     return int(answer)
            
            
        
        
        
        
        
        if len(problem_files)==3:
            
        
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
            
            
              
            
        
       
        
       
        
        else:
            return -1
                        
    
     
                
        
        
        cv.waitKey(0)
        cv.destroyAllWindows()
        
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
              


        