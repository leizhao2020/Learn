potential_actions = [(0,2),(2,0),(1,1),(0,1),(1,0)]
path=[]
class State:
    def __init__(self, left, right, boat):
        
        
        self.left = left
        self.right = right
        self.boat = boat
        
    def isgoal(self):
        return (self.left[0]==0 and self.left[1]==0)
        
    def isvalidstate(self):
        if (self.left[1]>self.left[0]>0) or (self.right[1]>self.right[0]>0):
            return False                
        if (0>self.left[1]>self.left[0]) or (0>self.right[1]>self.right[0]):
            return False
        return True    
        
    def next_state(current):
        nodes = []
            
        for action in potential_actions:
            next_state = current
            next_state.boat = 1- current.boat
            if current.boat == 0:
                next_state.right[0] += action[0]
                next_state.right[1] += action[1]
                next_state.left[0] -= action[0]
                next_state.left[1] -= action[1]
                
            elif current.boat == 1:
                next_state.left[0] += action[0]
                next_state.left[1] += action[1]
                next_state.right[0] -= action[0]
                next_state.right[1] -= action[1]
                
            if next_state.isvalidstate():
                nodes.append(next_state)
                path.append(action)
        return nodes

class SemanticNetsAgent:
    def __init__(self):
        #If you want to do any initial processing, add it here.
        
        pass
    
    

    
    def solve(self, initial_sheeps, initial_wolves):
        #Add your code here! Your solve method should receive
        #the initial number of sheep and wolves as integers,
        #and return a list of 2-tuples that represent the moves
        #required to get all sheep and wolves from the left
        #side of the river to the right.
        #
        #If it is impossible to move the animals over according
        #to the rules of the problem, return an empty list of
        #moves.
        
        
         
                    
        boat = 0
        right = [0,0]
        left = [initial_sheeps, initial_wolves]
        start_state = State(left, right, boat)
        
        if start_state.isgoal():
            return path 
        
        visited = set()
        queue = [start_state]
        while queue:
            state = queue.pop()
            if state.isgoal():
                return path
            visited.add(state)
            for neighbor in state.next_state():
                if neighbor in visited:
                    continue
                if neighbor not in queue:
                    queue.append(neighbor)
                
        
        pass

