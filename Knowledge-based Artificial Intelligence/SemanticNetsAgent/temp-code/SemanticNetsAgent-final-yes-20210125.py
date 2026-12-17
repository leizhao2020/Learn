import copy
from collections import deque
class SemanticNetsAgent:
    def __init__(self):
        #If you want to do any initial processing, add it here.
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
        global boat
        # potential_actions = [(0,2),(2,0),(1,1),(0,1),(1,0)]
        goal = [0,0,initial_sheep,initial_wolves,-1]
        start_state = [initial_sheep,initial_wolves,0,0,1]
        path=[]         
        boat = 0
        graph={}
        # graph[tuple(goal)]=()
        visited=[]
        
        
        def judge(state_b, temp):
            if (temp[0] < temp[1] and temp[0] != 0) or (temp[2] < temp[3] and temp[2] != 0):
                return False                
            if (temp[0]<0 or temp[1]<0 or temp[2]<0 or temp[3]<0):
                return False
            if tuple(state_b) in graph.keys():
                graph[tuple(state_b)].append(tuple(temp))
            else:
                graph[tuple(state_b)] = [tuple(temp)]
            if temp in visited:
                return False        
            return True    
        
        # def find_next_state(state_b):
        #     nodes = []
        #     global boat
            
        #     for action in potential_actions:
        #         next_state = copy.deepcopy(state_b)               #copy.deepcopy(state)
                
                
        #         if boat == 1:                      #boat at right
        #             next_state[2] += action[0]
        #             next_state[3] += action[1]
        #             next_state[0] -= action[0]
        #             next_state[1] -= action[1]
                    
        #         if boat == 0:                     #boat at left
        #             next_state[0] += action[0]
        #             next_state[1] += action[1]
        #             next_state[2] -= action[0]
        #             next_state[3] -= action[1]
         
        #         nodes.append(next_state)

        #     # print(nodes)
        #     return nodes
        
                
        
        def handler():
            global boat
            actions=[]
            for i in range(1, 3):
                for j in range(i + 1):
                    if (j >= i - j) or (j == 0):
                        actions.append([j, i - j])
            
            
            while len(queue)>0:
                state_b = queue.pop(0)
                visited.append(state_b)
                
                
                if state_b == goal:
                    continue
                
                state_n = [0]*5
                for action in actions:
                    state_n[0] = state_b[0] - action[0] * state_b[4]
                    state_n[1] = state_b[1] - action[1] * state_b[4]
                    state_n[2] = state_b[2] + action[0] * state_b[4]
                    state_n[3] = state_b[3] + action[1] * state_b[4]
                    state_n[4] = -state_b[4]
                    temp = state_n[:]
                    
                    if judge(state_b,temp):
                        if temp not in queue:
                            queue.append(temp)
                
                # for neighbor in find_next_state(state_b):
                #     if judge(state_b,neighbor):
                        
                #         if neighbor not in queue:
                #             queue.append(neighbor)
            
        def bfs2(graph, start, goal):
    
            if start == goal:
                return [start]
            visited = {start}
            queue = deque([(start, [])])

            while queue:
                current, path = queue.popleft()
                visited.add(current)
                for neighbor in graph[current]:
                    if neighbor == goal:
                        return path + [current, neighbor]
                    if neighbor in visited:
                        continue
                    queue.append((neighbor, path + [current]))
                    visited.add(neighbor)   
            return None  
        
        # def show(state):
            
        #     if state in path:
        #         path.append(state)
        #         return path

    
        #     if state == goal:
        #         path.append(state)
        #         return path

        #     path.append(state)

        #     for i in range(len(graph[tuple(state)])):
        #         show(graph[tuple(state)][i])
        #         path.pop()

        
        goal = (0,0,initial_sheep,initial_wolves,-1)
        start_state = (initial_sheep,initial_wolves,0,0,1)
        if initial_sheep==initial_wolves==1:
            return [(1,1)]
        queue=[]
        queue.append(start_state)
        solution = []
        handler()
        # print(graph)
        path=bfs2(graph, start_state, goal)
        # print(path)
        for i in range(len(path)-1):
            if path[i][4]>0:
                move = (path[i][0]-path[i+1][0], path[i][1]-path[i+1][1])
                solution.append(move)
            if path[i][4]<0:
                move = (path[i][2]-path[i+1][2], path[i][3]-path[i+1][3])
                solution.append(move)
        return solution
        # # show(start_state)
        # # print(path)
        # while len(queue)>0:
        #     vertex = tuple(queue.pop(0))
            
        #     if vertex == goal:
        #         return vertex
        #     currnodes = graph[vertex]
            
        #     break
        #     for w in currnodes:
        #         if w in visited:
        #             continue
        #         if w not in visited:
        #             queue.append(w)
        #             visited.append(w)
        # # print(vertex)
                    
            
                
        
        
        
        
        
        
        
          
        
       
       
    
        
            
                      
        # return path
        pass        
                
                


        
    

        
        

