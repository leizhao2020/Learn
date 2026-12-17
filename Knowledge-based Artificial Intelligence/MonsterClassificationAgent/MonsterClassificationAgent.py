from collections import defaultdict
import time
class MonsterClassificationAgent:
    def __init__(self):
        #If you want to do any initial processing, add it here.
        pass

    def solve(self, samples, new_monster):
        #Add your code here!
        #
        #The first parameter to this method will be a labeled list of samples in the form of
        #a list of 2-tuples. The first item in each 2-tuple will be a dictionary representing
        #the parameters of a particular monster. The second item in each 2-tuple will be a
        #boolean indicating whether this is an example of this species or not.
        #
        #The second parameter will be a dictionary representing a newly observed monster.
        #
        #Your function should return True or False as a guess as to whether or not this new
        #monster is an instance of the same species as that represented by the list.
        start=time.time()
        truedic={}
        truelist=[] 
        for i in samples:
            if i[1]:
                truelist.append(i[0])
        
        truedic = defaultdict(list)
        for i in range(len(truelist)-1):
            # truedic = dict(list(truelist[i].items()) + list(truelist[i+1].items()) +
            #         [(k, truelist[i][k] + truelist[i+1][k])
            #         for k in set(truelist[i+1])
            #         & set(truelist[i])])
        
            for d in (truelist[i], truelist[i+1]): 
                for key, value in d.items():
                    truedic[key].append(value)
        
        
        
                
        score = 12
        # values = list(new_monster.values())
        for k,h in truedic.items():
            for x,y in new_monster.items():
                if x==k:
                    if y not in list(h):
                        score -= 1
        
        if score > 9:
            return True
        if score <= 9:
            return False            
        
        end=time.time()
        return (end-start)                
            # if values[1] != 'black' and values[1] != 'white':
            #     if values[1] in 'blue, red, gray, purple':
            #         score -= 2
            #     # else:
            #         # score -= 1
            # if values[1] == 'white':
            #     score += 1        
            # if values[2] != 'fur':
            #     score -= 4
                    
            # if values[3] != 'paw' and values[3] != 'foot':
            #     if values[3] == 'none' or values[3] == 'talon':
            #         score -= 2
            #     # else:
            #     #     score -= 1
                    
            # # if values[4] > 2:
            # #     score -= 1
            # if values[4] == 0:
            #     score -= 2
                        
                    
            # if values[5] > 4:
            #     score -= 1
            # if values[6] > 2:
            #     score -= 1
            # if values[7] > 0:
            #     score -= 1
            # if not values[8]:
            #     score -= 1
            # if not values[9]:
            #     score -= 2        
            
            
                
            
            
        
        
        pass