from collections import deque

class SemanticNetsAgent:
    def __init__(self):
        #If you want to do any initial processing, add it here.
        global path
        global boat
        pass
    
    

    
    def solve(self, initial_sheep, initial_wolves):
        #Add your code here! Your solve method should receive
        #the initial number of sheep and wolves as integers,
        #and return a list of 2-tuples that represent the moves
        #required to get all sheep and wolves from the left
        #side of the river to the right.
        #
        #If it is impossible to move the animals over according
        #to the rules of the problem, return an empty list of
        #moves.
        potential_actions = [(0,2),(2,0),(1,1),(0,1),(1,0)]
        global path
        global boat
        path=[]         
        boat = 0
        right = [0,0]
        left = [initial_sheep, initial_wolves]
        start_state = [left, right]
        goal = [right, left]
        
        def isgoal(x):
            # if (x[0][0]==0 and x[0][1]==0):
            #     return True
            return (x[0][0]==0 and x[0][1]==0)
        
        def isvalidstate(y):
            # if (y[0][1]>y[0][0]>0) or (y[1][1]>y[1][0]>0):
            if (0<y[0][0]<y[0][1] or 0<y[1][0]<y[1][1]):
                return False                
            if (y[0][1]<0 or y[0][0]<0 or y[1][1]<0 or y[1][0]<0):
                return False
            
            return True    
            
       
        
        
        
        
        def find_next_state(state):
            nodes = []
            global path
            global boat
            
            for action in potential_actions:
                next_state = state.copy()
                
                
                if boat == 1:                      #boat at right
                    next_state[1][0] += action[0]
                    next_state[1][1] += action[1]
                    next_state[0][0] -= action[0]
                    next_state[0][1] -= action[1]
                    
                if boat == 0:                     #boat at left
                    next_state[0][0] += action[0]
                    next_state[0][1] += action[1]
                    next_state[1][0] -= action[0]
                    next_state[1][1] -= action[1]
            
                
                
                if isvalidstate(next_state):
                    nodes.append(next_state)
                    path.append(action)
            
            # print(nodes)
            boat = 1-boat
            
            return nodes
        

            # if left[0]==0 and left[1]==0:
            #     return path 
                    
        
        visited = []
        queue = [start_state]
            
            
        while queue:
            state = queue.pop()
            visited.append(state)
                
        # if isgoal(state):
            if state == goal:
                return path
                    
                
                
            for neighbor in find_next_state(state):
                    
                # print(path)
                if neighbor in visited:
                    continue
                # if neighbor not in queue:
                    #     queue.append(neighbor)
                    
                if neighbor == goal:
                    return path
                    
                queue.append(neighbor)
                visited.append(neighbor)
    
        
            
        print(path)              
        return path
        pass        
                
                


        
    

        
        

