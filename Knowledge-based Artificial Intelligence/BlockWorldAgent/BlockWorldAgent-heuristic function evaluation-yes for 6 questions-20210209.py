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
            nextactions=copy.deepcopy(actions)
            
            distance_lis=[]

            for state in nextstates:
                
                total_distance=0
                
                distance=0
                
                for i,j in state.items():
        
                    for m,n in goal.items():
            
                        if i==m:
                            if j[0]==n[0] and j[1]==n[1]:
                                distance=n[1]-j[1]
                            else:
                                distance=n[1]+j[1]
                        total_distance+=distance
                        
                
                distance_lis.append(total_distance)       
            # print(distance_lis)            
            position=distance_lis.index(min(distance_lis))
            yes_state=nextstates[position]
            yes_action=nextactions[position]
            # print(yes_state)
            # print(yes_action)
            
            return yes_state, yes_action
            
        def get_state(temp):
            state=copy.deepcopy(temp)
            nextstates=[]
            actions=[]

            freeblocks = []
            for i,j in state.items():
                if j[2]=='y':
                    freeblocks.append(i)
            # print(freeblocks)

        
            for moveblock in freeblocks:
                premoveblock=state[moveblock][0]
    
                for targetblock in freeblocks:
                    if targetblock==moveblock:
                        continue
                    if state[moveblock][0]!='t':
                        state[premoveblock][2]='y'
                        state[moveblock][0]=str(targetblock)
                        state[moveblock][1]=state[targetblock][1]+1
                        state[targetblock][2]='n'
           
                        nextstates.append(state)
                        actions.append((str(moveblock),str(targetblock)))
                        state = copy.deepcopy(temp)
                    else:
                        state[moveblock][0]=str(targetblock)
                        state[moveblock][1]=state[targetblock][1]+1
                        state[targetblock][2]='n'
                        
                        nextstates.append(state)
                        actions.append((str(moveblock),str(targetblock)))
                        state = copy.deepcopy(temp)


                if state[moveblock][0] != 't':        
                    state[premoveblock][2]='y'
                    state[moveblock][0]='t'
                    state[moveblock][1]=0
    
                    nextstates.append(state)
                    actions.append((str(moveblock),'Table'))
                    state = copy.deepcopy(temp)
            # print(nextstates)
            # print(actions)
            return nextstates,actions
        
        
        
        
        start = {}
        goal = {}
        state={}
        # action=[]
        for i in range(len(initial_arrangement)):
            start[initial_arrangement[i][0]]=['t',0,'n']        
            for j in range(1,len(initial_arrangement[i])):
                start[initial_arrangement[i][j]]=[str(initial_arrangement[i][j-1]), j, 'n']
            start[initial_arrangement[i][len(initial_arrangement[i])-1]]=[str(initial_arrangement[i][len(initial_arrangement[i])-2]), j, 'y'] 
        # print(start)

        for i in range(len(goal_arrangement)):
            goal[goal_arrangement[i][0]]=['t',0,'n']        
            for j in range(1,len(goal_arrangement[i])):
                goal[goal_arrangement[i][j]]=[str(goal_arrangement[i][j-1]), j, 'n']
            goal[goal_arrangement[i][len(goal_arrangement[i])-1]]=[str(goal_arrangement[i][len(goal_arrangement[i])-2]), j, 'y'] 
        # print(goal)
        
        state=start
        solution=[]
        for x in range(200):
            if state == goal:
                return solution
            
            currstates, actions = get_state(state)
        
        # print(currstates)
        # print(actions)
        
            yes_state, yes_action = judge(currstates,actions)
        
        # print(yes_state)
        # print(yes_action)
            solution.append(yes_action)
            state=copy.deepcopy(yes_state)
            # print(state)
            if state == goal:
                return solution

        pass


