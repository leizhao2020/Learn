# -*- coding: utf-8 -*-
"""
Created on Mon Feb  8 12:07:37 2021

@author: zhaoz
"""
start = {}
goal = {}
state={}
initial_arrangement=[["A", "B", "C"], ["D", "E"]]
goal_arrangement=[["D", "E", "A", "B", "C"]]
for i in range(len(initial_arrangement)):
    start[initial_arrangement[i][0]]=['t','n']
    for j in range(1,len(initial_arrangement[i])-1):
        
        start[initial_arrangement[i][j]]=[str(initial_arrangement[i][j-1]),'n']
            
    start[initial_arrangement[i][len(initial_arrangement[i])-1]]=[str(initial_arrangement[i][len(initial_arrangement[i])-2]),'y'] 

print(start)
startID = ''.join([str(i) for s in start.values() for i in s])
# print(startID)

for i in range(len(goal_arrangement)):
    goal[goal_arrangement[i][0]]=['t','n']
    for j in range(1,len(goal_arrangement[i])-1):
        
        goal[goal_arrangement[i][j]]=[str(goal_arrangement[i][j-1]),'n']
            
    goal[goal_arrangement[i][len(goal_arrangement[i])-1]]=[str(goal_arrangement[i][len(goal_arrangement[i])-2]),'y'] 
        
print(goal)
goalID = ''.join([str(i) for s in goal.values() for i in s])



freeblocks = []
for i,j in start.items():
    if j[1]=='y':
        freeblocks.append(i)

print(freeblocks)

# state = copy.deepcopy(temp)
nextstates=[]
actions=[]
state= {'A': ['t', 'n'], 'B': ['A', 'n'], 'C': ['B', 'y'], 'D': ['t', 'n'], 'E': ['D', 'y']}
      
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
            nextstates.append(state)
            actions.append((str(moveblock),str(targetblock)))
                    
        state[premoveblock][1]='y'
        state[moveblock][0]='t'
        stateID = ''.join([str(i) for s in state.values() for i in s])
        nextstates.append(state)
        actions.append((str(moveblock),'Table'))

print(nextstates)
print(actions)




total_distance=0
distance=0
distance_lis=[]
for state in nextstates:
    distance=0
    total_distance=0
    for i,j in state.items():
        for m,n in goal.items():
            
            if i==m:
                if j==n:
                    distance=1
                else:    
                    distance=-1
        total_distance+=distance
    distance_lis.append(total_distance)    
position=distance_lis.index(max(distance_lis))

print(distance_lis)
yes_state=nextstates[position]
yes_action=actions[position]
print(yes_state)
print(yes_action)

