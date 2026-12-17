import copy

class BlockWorldAgent:
    def __init__(self):
        #If you want to do any initial processing, add it here.
        pass

    def solve(self, initial_arrangement, goal_arrangement):
        #Add your code here! Your solve method should receive
		#as input two arrangements of blocks. The arrangements
		#will be given as lists of lists. The first item in each
		#list will be the bottom block on a stack, proceeding
		#upward. For example, this arrangement:
		#
		#[["A", "B", "C"], ["D", "E"]]
		#
		#...represents two stacks of blocks: one with B on top
		#of A and C on top of B, and one with E on top of D.
		#
		#Your goal is to return a list of moves that will convert
		#the initial arrangement into the goal arrangement.
		#Moves should be represented as 2-tuples where the first
		#item in the 2-tuple is what block to move, and the
		#second item is where to put it: either on top of another
		#block or on the table (represented by the string "Table").
		#
		#For example, these moves would represent moving block B
		#from the first stack to the second stack in the example
		#above:
		#
		#("C", "Table")
		#("B", "E")
		#("C", "A")
        def get_ID(temp):
            tempID=[]
            tempID=''.join([str(i) for s in temp.values() for i in s])
            return tempID
        
        def get_state(temp):
            state = copy.deepcopy(temp)
            nextstateID=[]
            action=[]
        
            for moveblock in freeblocks:
                premoveblock=state[moveblock][0]
                if state[moveblock][0] != 't':
                    for targetblock in freeblocks:
                        if targetblock==moveblock:
                            continue
                        state[premoveblock][1]='y'
                        state[moveblock][0]=str(targetblock)
                        state[targetblock][1]='n'
                        stateID = ''.join([str(i) for s in state.values() for i in s])
                        nextstateID.append(stateID)
                        action.append((str(moveblock),str(targetblock)))
                    
                    state[premoveblock][1]='y'
                    state[moveblock][0]='t'
                    stateID = ''.join([str(i) for s in state.values() for i in s])
                    nextstateID.append(stateID)
                    action.append((str(moveblock),'Table'))
                
                # if state[moveblock][0] == 'tab':
                #     for targetblock in freeblocks:
                #         if targetblock==moveblock:
                #             continue
                #         state[premoveblock][1]='y'
                #         state[moveblock][0]=str(targetblock)
                #         state[targetblock][1]='n'
                #         stateID = ''.join([str(i) for s in state.values() for i in s])
                #         nextstateID.append(stateID)
                #         action.append((str(moveblock),str(targetblock)))
            
            return nextstateID
        
        
        
        
        start = {}
        goal = {}
        state={}
        
        # t/tab:table, y:block is free to move, n:block is not free to move
        # {key:value} show each block's state, key:block name, value:[where is the block, free to move or not] 
        # stateID:str(values)
        
        
        for i in range(len(initial_arrangement)):
            start[initial_arrangement[i][0]]=['t','n']
            for j in range(1,len(initial_arrangement[i])-1):
        
                start[initial_arrangement[i][j]]=[str(initial_arrangement[i][j-1]),'n']
            
            start[initial_arrangement[i][len(initial_arrangement[i])-1]]=[str(initial_arrangement[i][len(initial_arrangement[i])-2]),'y'] 

        print(start)
        startID = ''.join([str(i) for s in start.values() for i in s])
        print(startID)
        for i in range(len(goal_arrangement)):
            goal[goal_arrangement[i][0]]=['t','n']
            for j in range(1,len(goal_arrangement[i])-1):
        
                goal[goal_arrangement[i][j]]=[str(goal_arrangement[i][j-1]),'n']
            
            goal[goal_arrangement[i][len(goal_arrangement[i])-1]]=[str(goal_arrangement[i][len(goal_arrangement[i])-2]),'y'] 
        
        # print(goal)
        goalID = ''.join([str(i) for s in goal.values() for i in s])
        # print(goalID)
        
        freeblocks = []
        for i,j in start.items():
            if j[1]=='y':
                freeblocks.append(i)
        # print(freeblocks)
        
        currstateID = get_state(start)
        
        print(currstateID)
        
        
        
        
        
        # def judge(state_b, temp):
        #     if (temp[0] < temp[1] and temp[0] != 0) or (temp[2] < temp[3] and temp[2] != 0):
        #         return False                
        #     if (temp[0]<0 or temp[1]<0 or temp[2]<0 or temp[3]<0):
        #         return False
        #     if tuple(state_b) in graph.keys():
        #         graph[tuple(state_b)].append(tuple(temp))
        #     else:
        #         graph[tuple(state_b)] = [tuple(temp)]
        #     if temp in visited:
        #         return False        
        #     return True    
       
        
        # def get_graph():
            
        #     actions=[]
        #     for i in range(1, 3):
        #         for j in range(i + 1):
        #             if (j >= i - j) or (j == 0):
        #                 actions.append([j, i - j])
            
            
        #     while len(queue)>0:
        #         state_b = queue.pop(0)
        #         visited.append(state_b)
                
                
        #         if state_b == goal:
        #             continue
                
        #         state_n = [0]*5
        #         for action in actions:
        #             state_n[0] = state_b[0] - action[0] * state_b[4]
        #             state_n[1] = state_b[1] - action[1] * state_b[4]
        #             state_n[2] = state_b[2] + action[0] * state_b[4]
        #             state_n[3] = state_b[3] + action[1] * state_b[4]
        #             state_n[4] = -state_b[4]
        #             temp = state_n[:]
                    
        #             if judge(state_b,temp):
        #                 if temp not in queue:
        #                     queue.append(temp)
        
        
        
        
        # def bfs2(graph, start, goal):
    
        #     if start == goal:
        #         return [start]
        #     visited = {start}
        #     queue = deque([(start, [])])

        #     while queue:
        #         current, path = queue.popleft()
        #         visited.add(current)
        #         for neighbor in graph[current]:
        #             if neighbor == goal:
        #                 return path + [current, neighbor]
        #             if neighbor in visited:
        #                 continue
        #             queue.append((neighbor, path + [current]))
        #             visited.add(neighbor)   
        #     return None  
        
        
        
        
        
        
        pass


