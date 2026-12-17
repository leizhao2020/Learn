import copy
from collections import deque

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
        
        # def judge(currstates, actions):
        #     nextstates=copy.deepcopy(currstates)
        #     tempactions=copy.deepcopy(actions)
        #     total_distance=0
        #     distance=0
        #     distance_lis=[]
        #     for state in nextstates:
        #         distance=0
        #         total_distance=0
        #         for i,j in state.items():
        #             for m,n in goal.items():
            
        #                 if i==m:
        #                     distance=abs(j[0]+n[0])+abs(j[1]+n[1])
        #                     total_distance+=distance
        #         distance_lis.append(total_distance)
        #     # print(distance_lis)
        #     position=distance_lis.index(min(distance_lis))
        #     yes_state=nextstates[position]
        #     yes_action=tempactions[position]
        #     # print(yes_state)
        #     # print(yes_action)
            
        #     return yes_state, yes_action
        
        
        def judge(stateID, temp):
            stateID=stateID
            temp=temp
            graph={}
            visited=[]
            if tuple(stateID) in graph.keys():
                graph[tuple(stateID)].append(tuple(temp))
            else:
                graph[tuple(stateID)] = [tuple(temp)]
            if temp in visited:
                return False        
            return True
        
        def get_listID(temp):
            tempID=[]
            list1=list(temp.keys())
            list2=list(temp.values())
        
            # startID=list(zip(list1,list2))
            for i in range(len(list1)):
                lis=(list1[i],list2[i][0],list2[i][1])
                tempID.append(lis)
            return tempID
        
        def get_stateID(temp):
            
            state = copy.deepcopy(temp)
            nextstates=[]
            actions=[]
            freeblocks = []
            tempblock=None
            nextstateIDs=[]

            # for x in range(1,len(state)):
            #     num=0
            #     for j in state:            
            #         if j[1]==x and j[2]>num:
            
            #             num=j[2]
            #             tempblock=j
            #     if num!=0:        
            #         freeblocks.append(tempblock)
            # for j in state:    
            #     if j[1]==0 and j[2]==0:
            #         freeblocks.append(j)
            stack={}
            for x in range(len(state)-1):
                for i,j in state.items():
                    if j[0]==x:
                        stack[x]=i
            freeblocks=list(stack.values())

    
            for moveblock in freeblocks:
        
                for targetblock in freeblocks:
        
                    if targetblock != moveblock:
                
            
                        for x in state:
                            y=list(x)
                            if moveblock[0] in y:
                                y[1]=targetblock[1]
                                y[2]=targetblock[2]+1
                            
                                
                                nextstates.append(state)
                    
                                # actions.append((str(moveblock),str(targetblock)))
                                state=copy.deepcopy(temp)
            
                if moveblock[2] != 0:
        
                    for x in state:
                        if moveblock[0] in x:            
                            x[1]=0
                            x[2]=0
                    
                            nextstates.append(state)
                
                            # actions.append((str(moveblock),'Table'))
                            state=copy.deepcopy(temp)
            
            
            # for nextstate in nextstates:
            #     nextstateID=get_listID(nextstate)
            #     nextstateIDs.append(nextstateID)
            
            return nextstateIDs
        
        
        def get_graph():
            queue=[]
            queue.append(startID)
            while len(queue)>0:
                stateID = queue.pop(0)
                visited.append(stateID)
                
                
                if stateID == goal:
                    continue
                
                
                temp = get_stateID(stateID)
                    
                if judge(stateID,temp):
                    if temp not in queue:
                        queue.append(temp)
            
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
            
        
        
        
        
        
        start = {}
        goal = {}
        state={}
        action=[]
        graph={}
        visited=[]
        startID=[]
        goalID=[]
        
        for i in range(len(initial_arrangement)):
            
            for j in range(len(initial_arrangement[i])):
        
                start[initial_arrangement[i][j]]=[i,j]

        # print(start)
        startID=get_listID(start)
        
        print(startID)
                
        for i in range(len(goal_arrangement)):
            
            for j in range(len(goal_arrangement[i])):
        
                goal[goal_arrangement[i][j]]=[i,j]

        
        goalID=get_listID(goal)
        print(goalID)
        
        state=start
        solution=[]
        
        # print(currstateID)
        queue=[]
        queue.append(startID)
        get_graph()
        print(graph)
        # path=bfs2(graph, start_state, goal)
        # print(path)
            # if state==goal:
            #     return solution
        # for i in range(len(start)):
        #     if state==goal:
        #         return solution
        #     currstates, actions = get_state(state)
        #     print(currstates)
        #     print(actions)    
        #     nextstates=copy.deepcopy(currstates)
        #     tempactions=copy.deepcopy(actions)
        #     total_distance=0
        #     distance=0
        #     distance_lis=[]
        #     for x in nextstates:
        #         distance=0
        #         total_distance=0
        #         for i,j in x.items():
        #             for m,n in goal.items():
            
        #                 if i==m:
        #                     distance=abs(j[0]-n[0])+abs(j[1]-n[1])
        #                     total_distance+=distance
        #         distance_lis.append(total_distance)
        #     print(distance_lis)
        #     position=distance_lis.index(min(distance_lis))
        #     yes_state=nextstates[position]
        #     yes_action=tempactions[position]
        #     # print(yes_state)
        #     # print(yes_action)
        # # yes_state, yes_action = judge(currstates,actions)
        # # print(yes_state)
        # # print(yes_action)
        #     solution.append(yes_action)
        #     state=copy.deepcopy(yes_state)
            
            
        
        
        
        
        
        pass


