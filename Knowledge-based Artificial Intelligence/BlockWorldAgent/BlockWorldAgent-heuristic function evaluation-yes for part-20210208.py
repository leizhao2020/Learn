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
                            if j[1]==n[1]:
                                distance=j[1]
                            else:    
                                distance=-j[1]
                            total_distance+=distance
                distance_lis.append(total_distance)    
            position=distance_lis.index(max(distance_lis))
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
            tempstate=copy.deepcopy(state)

            # for x in range(len(state)-1):
            #     num=0
            #     for i,j in state.items():
            #         if j[0]==x and j[1]>num:
            
            #             num=j[1]
            #             tempblock=i
            #     if num!=0:        
            #         freeblocks.append(tempblock)
            # for i,j in state.items():
            #     if j[0]==0 and j[1]==0:
            #         freeblocks.append(i)
            stack={}
            for x in range(len(state)-1):
                for i,j in state.items():
                    if j[0]==x:
                        stack[x]=i
            freeblocks=list(stack.values())

            for moveblock in freeblocks:
                
               
                for targetblock in freeblocks:
                    if targetblock==moveblock:
                        continue
                        
                    state[moveblock][0]=state[targetblock][0]
                    state[moveblock][1]=state[targetblock][1]+1
                        
                    nextstates.append(state)
                    actions.append((str(moveblock),str(targetblock)))
                    state=copy.deepcopy(tempstate)
                    
                if state[moveblock][1]!=0:        
                    state[moveblock][0]=len(freeblocks)
                    state[moveblock][1]=0
                    
                    nextstates.append(state)
                    actions.append((str(moveblock),'Table'))
                    state=copy.deepcopy(tempstate)
            
            # print(actions)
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
        
        state=copy.deepcopy(start)
        solution=[]
        while True:
            
            
            currstates, actions = get_state(state)
        
            # print(currstates)
        
            yes_state, yes_action = judge(currstates,actions)
        
            print(yes_state)
            print(yes_action)
            solution.append(yes_action)
            state=copy.deepcopy(yes_state)
            # print(state)
            if state == goal:
                return solution

        pass


