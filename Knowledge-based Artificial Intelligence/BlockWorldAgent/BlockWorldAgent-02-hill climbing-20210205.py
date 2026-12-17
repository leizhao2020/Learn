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
        
        def judge(currstates, actions):
            nextstates=copy.deepcopy(currstates)
            tempactions=copy.deepcopy(actions)
            total_distance=0
            distance=0
            distance_lis=[]
            for state in nextstates:
                distance=0
                total_distance=0
                for i,j in state.items():
                    for m,n in goal.items():
            
                        if i==m:
                            distance=abs(j[0]-n[0])+abs(j[1]-n[1])
                            total_distance+=distance
                distance_lis.append(total_distance)
            # print(distance_lis)
            position=distance_lis.index(min(distance_lis))
            yes_state=nextstates[position]
            yes_action=tempactions[position]
            # print(yes_state)
            # print(yes_action)
            
            return yes_state, yes_action
            
        def get_state(temp):
            state = copy.deepcopy(temp)
            nextstates=[]
            actions=[]
            freeblocks = []
            tempblock=None


            for x in range(len(state)-1):
                num=0
                for i,j in state.items():
                    if j[0]==x and j[1]>num:
            
                        num=j[1]
                        tempblock=i
                if num!=0:        
                    freeblocks.append(tempblock)
 

            for moveblock in freeblocks:
                
                if state[moveblock][1] != 0:
                    for targetblock in freeblocks:
                        if targetblock==moveblock:
                            continue
                        
                        state[moveblock][0]=state[targetblock][0]
                        state[moveblock][1]=state[targetblock][1]+1
                        
                        nextstates.append(state)
                        actions.append((str(moveblock),str(targetblock)))
                        state=copy.deepcopy(temp)
                    
                    state[moveblock][0]=0
                    state[moveblock][1]=0
                    
                    nextstates.append(state)
                    actions.append((str(moveblock),'Table'))
                    state=copy.deepcopy(temp)
            
            return nextstates,actions
        
        
        
        
        start = {}
        goal = {}
        state={}
        action=[]

        
        for i in range(len(initial_arrangement)):
            
            for j in range(len(initial_arrangement[i])):
        
                start[initial_arrangement[i][j]]=[i,j]

        # print(start)

        for i in range(len(goal_arrangement)):
            
            for j in range(len(goal_arrangement[i])):
        
                goal[goal_arrangement[i][j]]=[i,j]

        # print(goal)
    
        state=start
        solution=[]
        while True:
            if state == goal:
                return solution
            
            currstates, actions = get_state(state)
        
        # print(currstates)
        
            yes_state, yes_action = judge(currstates,actions)
        
        # print(yes_state)
        # print(yes_action)
            solution.append(yes_action)
            state=copy.deepcopy(yes_state)
            print(state)
            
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


