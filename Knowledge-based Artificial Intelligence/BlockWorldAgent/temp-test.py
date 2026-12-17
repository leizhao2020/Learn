# -*- coding: utf-8 -*-
"""
Created on Thu Jan 28 09:31:42 2021

@author: zhaoz
"""
import numpy as np
import math
import copy
from collections import deque
  

start = {}
goal = {}
initial_arrangement = [["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]]
# length1 = len(initial_arrangement)
goal_arrangement = [["H", "E", "F", "A", "C"], ["B", "D"], ["G", "I"]]
# for i in range(length1):
#     start[initial_arrangement[i][0]]=['tab','n']
#     for j in range(1,len(initial_arrangement[i])-1):
        
#         start[initial_arrangement[i][j]]=[str(initial_arrangement[i][j-1]),'n']
            
#     start[initial_arrangement[i][len(initial_arrangement[i])-1]]=[str(initial_arrangement[i][len(initial_arrangement[i])-2]),'y'] 

for i in range(len(initial_arrangement)):
    start[initial_arrangement[i][0]]=['t',0,'n']        
    for j in range(1,len(initial_arrangement[i])):
        # for k in range(1, len(initial_arrangement[i])):
            
        start[initial_arrangement[i][j]]=[str(initial_arrangement[i][j-1]), j, 'n']
        # start[initial_arrangement[i][j]]=[0,j]

    start[initial_arrangement[i][len(initial_arrangement[i])-1]]=[str(initial_arrangement[i][len(initial_arrangement[i])-2]), j, 'y'] 
print(start)

for i in range(len(goal_arrangement)):
    goal[goal_arrangement[i][0]]=['t',0,'n']        
    for j in range(1,len(goal_arrangement[i])):
        # for k in range(1, len(initial_arrangement[i])):
            
        goal[goal_arrangement[i][j]]=[str(goal_arrangement[i][j-1]), j, 'n']
        # start[initial_arrangement[i][j]]=[0,j]

    goal[goal_arrangement[i][len(goal_arrangement[i])-1]]=[str(goal_arrangement[i][len(goal_arrangement[i])-2]), j, 'y'] 
print(goal)


temp=start
state = copy.deepcopy(temp)
nextstates=[]
actions=[]

freeblocks = []
for i,j in temp.items():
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
            # stateID = ''.join([str(i) for s in state.values() for i in s])
            nextstates.append(state)
            actions.append((str(moveblock),str(targetblock)))
            state = copy.deepcopy(temp)
        else:
            state[moveblock][0]=str(targetblock)
            state[moveblock][1]=state[targetblock][1]+1
            state[targetblock][2]='n'
            # stateID = ''.join([str(i) for s in state.values() for i in s])
            nextstates.append(state)
            actions.append((str(moveblock),str(targetblock)))
            state = copy.deepcopy(temp)

# for moveblock in freeblocks:
    if state[moveblock][0] != 't':        
        state[premoveblock][2]='y'
        state[moveblock][0]='t'
        state[moveblock][1]=0
    # stateID = ''.join([str(i) for s in state.values() for i in s])
        nextstates.append(state)
        actions.append((str(moveblock),'Table'))
        state = copy.deepcopy(temp)
# print(nextstates)
# print(actions)
# graph={}
# for x in nextstates:
#     if str(state) in graph.keys():
#         graph[str(state)].append(str(x))
#     else:
#         graph[str(state)] = [str(x)]
# print(graph)                    


distance_lis1=[]
distance_lis2=[]
distance_lis=[]
w_lis=[]
# nextstates=[{'A': ['t', 0, 'n'], 'B': ['A', 1, 'y'], 'C': ['F', 3, 'y'], 'D': ['t', 0, 'n'], 'E': ['D', 1, 'n'], 'F': ['E', 2, 'n'], 'G': ['t', 0, 'n'], 'H': ['G', 1, 'n'], 'I': ['H', 2, 'y']}, {'A': ['t', 0, 'n'], 'B': ['A', 1, 'y'], 'C': ['I', 3, 'y'], 'D': ['t', 0, 'n'], 'E': ['D', 1, 'n'], 'F': ['E', 2, 'y'], 'G': ['t', 0, 'n'], 'H': ['G', 1, 'n'], 'I': ['H', 2, 'n']}, {'A': ['t', 0, 'n'], 'B': ['A', 1, 'y'], 'C': ['t', 0, 'y'], 'D': ['t', 0, 'n'], 'E': ['D', 1, 'n'], 'F': ['E', 2, 'y'], 'G': ['t', 0, 'n'], 'H': ['G', 1, 'n'], 'I': ['H', 2, 'y']}, {'A': ['t', 0, 'n'], 'B': ['A', 1, 'n'], 'C': ['B', 2, 'n'], 'D': ['t', 0, 'n'], 'E': ['D', 1, 'y'], 'F': ['C', 3, 'y'], 'G': ['t', 0, 'n'], 'H': ['G', 1, 'n'], 'I': ['H', 2, 'y']}, {'A': ['t', 0, 'n'], 'B': ['A', 1, 'n'], 'C': ['B', 2, 'y'], 'D': ['t', 0, 'n'], 'E': ['D', 1, 'y'], 'F': ['I', 3, 'y'], 'G': ['t', 0, 'n'], 'H': ['G', 1, 'n'], 'I': ['H', 2, 'n']}, {'A': ['t', 0, 'n'], 'B': ['A', 1, 'n'], 'C': ['B', 2, 'y'], 'D': ['t', 0, 'n'], 'E': ['D', 1, 'y'], 'F': ['t', 0, 'y'], 'G': ['t', 0, 'n'], 'H': ['G', 1, 'n'], 'I': ['H', 2, 'y']}, {'A': ['t', 0, 'n'], 'B': ['A', 1, 'n'], 'C': ['B', 2, 'n'], 'D': ['t', 0, 'n'], 'E': ['D', 1, 'n'], 'F': ['E', 2, 'y'], 'G': ['t', 0, 'n'], 'H': ['G', 1, 'y'], 'I': ['C', 3, 'y']}, {'A': ['t', 0, 'n'], 'B': ['A', 1, 'n'], 'C': ['B', 2, 'y'], 'D': ['t', 0, 'n'], 'E': ['D', 1, 'n'], 'F': ['E', 2, 'n'], 'G': ['t', 0, 'n'], 'H': ['G', 1, 'y'], 'I': ['F', 3, 'y']}, {'A': ['t', 0, 'n'], 'B': ['A', 1, 'n'], 'C': ['B', 2, 'y'], 'D': ['t', 0, 'n'], 'E': ['D', 1, 'n'], 'F': ['E', 2, 'y'], 'G': ['t', 0, 'n'], 'H': ['G', 1, 'y'], 'I': ['t', 0, 'y']}]
# goal={'H': ['t', 0, 'n'], 'E': ['H', 1, 'n'], 'F': ['E', 2, 'n'], 'A': ['F', 3, 'n'], 'C': ['A', 4, 'y'], 'B': ['t', 0, 'n'], 'D': ['B', 1, 'y'], 'G': ['t', 0, 'n'], 'I': ['G', 1, 'y']}
# actions=[('C', 'F'), ('C', 'I'), ('C', 'Table'), ('F', 'C'), ('F', 'I'), ('F', 'Table'), ('I', 'C'), ('I', 'F'), ('I', 'Table')]
# for state in nextstates:
#     total=0
#     total_distance=0
#     total_w=0
#     distance=0
#     w=0
#     for i,j in state.items():
        
#         for m,n in goal.items():
            
#             if i==m:
#                 if j[0]==n[0] and j[1]==n[1]:
#                     w=w+1
                
#                     total_w+=w

#     w_lis.append(total_w)
# print(w_lis)
# print(goal)
# print(nextstates)
index=0
stack=[]
for i,j in start.items():
    if j[2]=='y':
        stack[index]=i
        while True:
            if j[0]==0:
                break
            else:
                stack[index]=j[0]
            index+=1
            
for state in nextstates:
    cost1=0
    total_distance1=0
    total_distance2=0
    total_w=0
    distance1=0
    distance2=0
    total_distance=0
    w=0
    count=0
    total_count=0
    for i,j in state.items():
        
        for m,n in goal.items():
            
            if i==m:
                if j[0]==n[0] and j[1]==n[1]:
                    cost1+=1
                
                # if j[0]==n[0] and j[1]==n[1]:
                #     count=j[1]
                # else:
                #     count=-j[1]
                
                # if j[0]==n[0] and j[1]==n[1]:
                #     distance1=n[1]-j[1]
                #     if abs(distance1)>=2:
                #         distance2=distance1*4
                #     if abs(distance1)<2:
                #         distance2=distance1*2
                # else:
                #     distance1=n[1]+j[1]
                #     if abs(distance1)>=2:
                #         distance2=distance1*4
                #     if abs(distance1)<2:
                #         distance2=distance1*2
                
                
                total_distance=cost1
           
        # for k,l in start.items():
        #     if i==k:
        #         if j[0]==l[0] and j[1]==l[1]:
        #             distance2=j[1]-l[1]
        #         else:
        #             distance2=j[1]+l[1]
        # total_distance2+=distance2
    
                
    distance_lis.append(total_distance)       
print(distance_lis)
yes_states=[]
yes_actions=[]

distance_min=min(distance_lis)
for j in range(len(distance_lis)):
    if distance_lis[j]==distance_min:
        yes_states.append(nextstates[j])
        yes_actions.append(actions[j])

print(yes_states)
print(yes_actions)        
# state={}

# for x in yes_states:
#     total_distance1=0
#     total_distance2=0
#     total_w=0
#     distance1=0
#     distance2=0
#     total_distance=0
#     w=0
#     count=0
#     total_count=0
#     for i,j in x.items():
        
#         for m,n in goal.items():
#             if i==m:
#                 if j[0]==n[0] and j[1]==n[1]:
#                     distance1=n[1]-j[1]
#                 else:
#                     distance1=n[1]+j[1]
                
#                 if abs(distance1)!=1:
#                     distance2=distance1*4
#                 else:
#                     distance2=distance1*2
        
#         total_distance1+=distance2
#     distance_lis1.append(total_distance1)
# print(distance_lis1)
# position=distance_lis1.index(min(distance_lis1))
# yes_state=yes_states[position]
# yes_action=yes_actions[position]
# if abs(distance1)>=2:
#     distance2=distance1*4
# if abs(distance1)<2:
#     distance2=distance1*2
# print(yes_state)
# print(yes_action) 

            # if i==m:
            #     if j[0]!=n[0] or j[1]!=n[1]:
            #         w+=1
            # total_w+=w
    # total=total_distance+total_w
    # print(total_w)
    # print(total_distance)
#     distance_lis1.append(total_distance1)
#     distance_lis2.append(total_distance2)           
# print(distance_lis1)
# print(distance_lis2)
            
# position=[]
# graph={}
# dis_lis=[]
# act_lis=[]
# distance_min=min(distance_lis)
# print(distance_min)
# for j in range(len(distance_lis)):
#     if distance_lis[j]==distance_min:
#         dis_lis.append(nextstates[j])
#         act_lis.append(actions[j])

# # for i in position:
# #     graph[actions[i]]=nextstates[i]
# print(act_lis)
# print(dis_lis)

# for i in range(len(yes_states)):
#     if judge(state_b,yes_states[i]):
#         if yes_states[i] not in queue:
#             queue.append(yes_states[i])

# yes_state=nextstates[position]
# yes_action=actions[position]
# print(yes_state)
# print(yes_action)

# startID=[]
# list1=list(start.keys())
# list2=list(start.values())
# for i in range(len(list1)):
#     lis=(list1[i],list2[i][0],list2[i][1])
#     startID.append(lis)
# print(startID)
for i in range(len(goal_arrangement)):
            
    for j in range(len(goal_arrangement[i])):
        
        goal[goal_arrangement[i][j]]=[i,j]

# print(goal)

# temp=start
# y=0
# stack=[]
# for x in range(len(temp)):
#     for i,j in temp.items(): 
#         if j[0]==x:
#             y+=1
#     if y!=0:
#         stack.append(y)
#         y=0
# print(stack)




# # templist=[]
# # for x in range(len(temp)):
# #     for i,j in temp.items():
# #         if j[0]==x:
# #             templist.append(j)
# #             num=max(templist,key=itemgetter(1))[0]
# #             print(num)
                
                

# premoveblock=[]
# key_list = list(temp.keys())
# val_list = list(temp.values())

# temp={'A': [0, 0], 'B': [0, 1], 'C': [0, 2], 'D': [1, 0], 'E': [1, 1]}
# freeblock=[]
# tempblock=None
# for x in range(len(temp)-1):
#     num=0
#     for i,j in temp.items():
#         if j[0]==x and j[1]>num:
            
#             num=j[1]
#             tempblock=i
#     if num!=0:        
#         freeblock.append(tempblock)

# print(freeblock)

# for block in freeblock:
#     for i,j in temp.items():
        
#         premoveblock_val= [temp[block][0],temp[block][1]-1]
#         if j==premoveblock_val:
#             premoveblock.append(i)




# print(premoveblock)
# # max(lis,key=itemgetter(1))[0] 
# # y=list(temp.values())
# # x=np.array(y)
# # print(x)




        


# # for x in range(len(stack)-1):
# #     for i,j in temp.items():
# #         if j[1]==stack[x]-1:
# #             freeblocks.append(i)
# # print(freeblocks)
        
        

# state = [('A', 't', 0), ('B', 'A', 1), ('C', 'B', 2), ('D', 't', 0), ('E', 'D', 1)]
# nextstate=[]
# action=[]
# freeblocks = []
# tempblock=None
# stack={}

# count=0
# queue = state
# print(queue)

# prevblock=None
# prevnum=0

# while len(queue)>0:
#     temp=queue.pop(0)
#     if temp[1]=='t':
#         continue
#     if temp[1]==prevblock and temp[2]>prevnum:
#         freeblocks.append(temp[0])
#     prevblock=temp[0]
#     prevnum=temp[2]
    
        
#     if temp[1]!='t':
#         tempblock=temp[0]
        
#     if temp[1]=='t':
#         freeblocks.append(tempblock)
#         continue
            
        
#     #         # prevblock=i
#     #     # prevblock=i
        
#     # if tempblock not in freeblocks:
#     #     freeblocks.append(tempblock)

# print(freeblocks)

# # for x in range(len(stack)):
# #     for i,j in stack.items():
# #         if i==x:
# #             freeblocks.append(j)
# # print(freeblocks)




# # for x in range(len(state)-1):
# #     num=0
# #     for i,j in state.items():

# #         if j[0]==x and j[1]>num:
            
# #             num=j[1]
# #             tempblock=i
# #     if num!=0:        
# #         freeblocks.append(tempblock)

# # for i,j in state.items():
# #     if j[1]==0 and j[0]==0:
# #         freeblocks.append(i)

    
# print(freeblocks)
# nextstates=[]
# actions=[]
# tempstate=copy.deepcopy(state)
# for moveblock in freeblocks:
                
#     # if state[moveblock][1] != 0:
#     for targetblock in freeblocks:
#         if targetblock==moveblock:
#             continue
                        
#         state[moveblock][0]=state[targetblock][0]
#         state[moveblock][1]=state[targetblock][1]+1
                        
#         nextstates.append(state)
#         actions.append((str(moveblock),str(targetblock)))
#         state=copy.deepcopy(tempstate)
    
#     if state[moveblock][1]!=0:                 
#         state[moveblock][0]=len(freeblocks)
#         state[moveblock][1]=0
                        
#         nextstates.append(state)
#         actions.append((str(moveblock),'Table'))
#         state=copy.deepcopy(tempstate)
    
# print(nextstates)
# print(actions)

# total_distance=0
# distance=0
# distance_lis=[]
# nextstates = [{'A': [1, 2], 'B': [3, 0], 'C': [2, 0], 'D': [1, 0], 'E': [1, 1]}, {'A': [2, 1], 'B': [3, 0], 'C': [2, 0], 'D': [1, 0], 'E': [1, 1]}, {'A': [3, 1], 'B': [3, 0], 'C': [2, 0], 'D': [1, 0], 'E': [1, 1]}, {'A': [0, 0], 'B': [3, 0], 'C': [2, 0], 'D': [1, 0], 'E': [0, 1]}, {'A': [0, 0], 'B': [3, 0], 'C': [2, 0], 'D': [1, 0], 'E': [2, 1]}, {'A': [0, 0], 'B': [3, 0], 'C': [2, 0], 'D': [1, 0], 'E': [3, 1]}, {'A': [0, 0], 'B': [3, 0], 'C': [2, 0], 'D': [1, 0], 'E': [4, 0]}, {'A': [0, 0], 'B': [3, 0], 'C': [0, 1], 'D': [1, 0], 'E': [1, 1]}, {'A': [0, 0], 'B': [3, 0], 'C': [1, 2], 'D': [1, 0], 'E': [1, 1]}, {'A': [0, 0], 'B': [3, 0], 'C': [3, 1], 'D': [1, 0], 'E': [1, 1]}, {'A': [0, 0], 'B': [0, 1], 'C': [2, 0], 'D': [1, 0], 'E': [1, 1]}, {'A': [0, 0], 'B': [1, 2], 'C': [2, 0], 'D': [1, 0], 'E': [1, 1]}, {'A': [0, 0], 'B': [2, 1], 'C': [2, 0], 'D': [1, 0], 'E': [1, 1]}]
# # action=[('C', 'E'), ('C', 'Table'), ('E', 'C'), ('E', 'Table')]
# goal={'D': [0, 0], 'E': [0, 1], 'A': [0, 2], 'B': [0, 3], 'C': [0, 4]}
# for state in nextstates:
#     distance=0
#     total_distance=0
#     for i,j in state.items():
        
#         for m,n in goal.items():
            
#             if i==m:
#                 distance=abs(n[0]-j[0])+abs(n[1]-j[1])
                
#                 total_distance+=distance
#     distance_lis.append(total_distance)       
# print(distance_lis)            
# position=distance_lis.index(max(distance_lis))
# yes_state=nextstates[position]
# yes_action=actions[position]
# print(yes_state)
# print(yes_action)
    

# if j[1]==n[1]:
# distance=j[1]
# else:    
# distance=-j[1]
                
                
# x1,y1=(1,2),(0,1)

# x2,y2=(0,1),(0,0)

# x3,y3=(0,1),(1,2)
                
# d1=math.sqrt((y1[0]-y2[0])**2+(y1[1]-y2[1])**2)
# d2=math.sqrt((y1[0]-y3[0])**2+(y1[1]-y3[1])**2)
# print(d1,d2)
                