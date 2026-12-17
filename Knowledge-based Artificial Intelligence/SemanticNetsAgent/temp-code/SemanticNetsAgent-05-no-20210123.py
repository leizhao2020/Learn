import copy

class SemanticNetsAgent:
    def __init__(self):
        #If you want to do any initial processing, add it here.
        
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
        potential_actions = [(2,0),(0,2),(1,1),(0,1),(1,0)]
       
        
        path=[]         
        boat = 0
        right = [0,0]
        left = [initial_sheep, initial_wolves]
        start_state = [left, right]
        goal = [right, left]         
        visited = []
        queue = [start_state]
 
        
        def isgoal(x):
            # if (x[0][0]==0 and x[0][1]==0):
            #     return True
            return (x[0][0]==0 and x[0][1]==0)
        
        def isvalidstate(next_state):
            global visited
            # if (y[0][1]>y[0][0]>0) or (y[1][1]>y[1][0]>0):
            if (0<next_state[0][0]<next_state[0][1] or 0<next_state[1][0]<next_state[1][1]):
                return False                
            if (next_state[0][1]<0 or next_state[0][0]<0 or next_state[1][1]<0 or next_state[1][0]<0):
                return False
            
            return True    
        
        
        # def judge(state_b, state):
        #     if (0<next_state[0][0]<next_state[0][1] or 0<next_state[1][0]<next_state[1][1]):
        #         return False                
        #     if (next_state[0][1]<0 or next_state[0][0]<0 or next_state[1][1]<0 or next_state[1][0]<0):
        #         return False
        #     if tuple(state_b) in graph.keys():
        #         graph[tuple(state_b)].append(tuple(state))
        #     else:
        #         graph[tuple(state_b)] = [tuple(state)]
        #     if state in visited:
        #         return False
        #     return True
        
        
        # def find_next_state(state,boat):
        #     nodes = []
        #     path={}
            
        #     for action in potential_actions:
        #         next_state = copy.deepcopy(state)
                
        #         # print(next_state)
        #         # print(boat)
                
        #         if boat == 1:                      #boat at right
        #             next_state[1][0] += action[0]
        #             next_state[1][1] += action[1]
        #             next_state[0][0] -= action[0]
        #             next_state[0][1] -= action[1]
                    
        #         if boat == 0:                     #boat at left
        #             next_state[0][0] += action[0]
        #             next_state[0][1] += action[1]
        #             next_state[1][0] -= action[0]
        #             next_state[1][1] -= action[1]
            
                                    
                
        #         if isvalidstate(next_state):
        #             nodes.append(next_state)
        #             path[next_state].append(action)
                
        #         # if next_state not in visited:
        #         #     path.append(action)
        #     # print(path)
        #     # print(nodes)
            
        #     return nodes
       
       
        
        while queue:
            state = queue.pop()
            visited.append(state)
            boat=1-boat
            if state == goal:
                return path
 
            for action in potential_actions:
                next_state = copy.deepcopy(state)
                
                # print(next_state)
                # print(boat)
                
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
            
                if next_state == goal:
                    return path
                
                if isvalidstate(next_state):
                    
 
            # for neighbor in find_next_state(state,boat):
                
                
                    
                    if next_state in visited:
                        continue
                    # if neighbor not in queue:
                    #     queue.append(neighbor)
                    queue.append(next_state)
                    visited.append(next_state)
                    path.append(action)
                    if next_state == goal:
                        return path
                
        
        # return path
        pass        
                
                


        
    

        
        

