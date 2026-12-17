# -*- coding: utf-8 -*-
"""
Created on Sat Feb  6 10:04:30 2021

@author: zhaoz
"""

import copy
from collections import deque

# start = {}
# goal = {}
# state={}
# action=[]
# graph={}
# visited=[]
# startID=[]
# goalID=[]
        
# for i in range(len(initial_arrangement)):
            
#     for j in range(len(initial_arrangement[i])):
        
#         start[initial_arrangement[i][j]]=[i,j]

# print(start)
# startID=get_listID(start)
        
# print(startID)
                
# for i in range(len(goal_arrangement)):
            
#     for j in range(len(goal_arrangement[i])):
        
#         goal[goal_arrangement[i][j]]=[i+1,j]

# goalID=get_listID(goal)
nextstates=[]
actions=[]
freeblocks = []
tempblock=None
nextstateIDs=[]



temp=[('A', 0, 0), ('B', 0, 1), ('C', 0, 2), ('D', 1, 0), ('E', 1, 1)]
state=temp
stack={}
for x in range(len(state)-1):
    for j in state:
        if j[1]==x:
            stack[x]=j
freeblocks=list(stack.values())
print(freeblocks)

state_lis=[]
for i in state:
    j=list(i)
    state_lis.append(j)
# print(state_lis)
temp_lis=[]
for i in temp:
    j=list(i)
    temp_lis.append(j)

  
for moveblock in freeblocks:
    for targetblock in freeblocks:
        if targetblock != moveblock:
            for x in state_lis:
                # y=list(x)
                if moveblock[0] in x:
                    x[1]=targetblock[1]
                    x[2]=targetblock[2]+1
                    nextstates.append(state_lis)
                    state_lis=copy.deepcopy(temp_lis)
            
    if moveblock[2] != 0:
        
        for x in state_lis:
            if moveblock[0] in x:            
                x[1]=len(freeblocks)
                x[2]=0
                    
                nextstates.append(state_lis)
                state_lis=copy.deepcopy(temp_lis)
print(nextstates)
m=[]
nextstates_tup=[]

for i in nextstates:
    for j in i:
        k=tuple(j)
        m.append(k)
    n=tuple(m)
nextstates_tup.append(n)
print(nextstates_tup)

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



# temp = [('A', 1, 0), ('B', 1, 1), ('C', 1, 2), ('D', 2, 0), ('E', 2, 1)]
# state = [('A', 1, 0), ('B', 1, 1), ('C', 1, 2), ('D', 2, 0), ('E', 2, 1)]
# nextstates=[]
# actions=[]
# freeblocks = []
# tempblock=None
# nextstateIDs=[]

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
# # print(freeblocks)

# for moveblock in freeblocks:
        
#     for targetblock in freeblocks:
        
#         if targetblock != moveblock:
                
            
#             for y in state:
#                 k=list(y)
#                 if moveblock[0] in k:
#                     k[1]=targetblock[1]
#                     k[2]=targetblock[2]+1
#             for y in state:
#                 l=tuple(y)
                
#             nextstates.append(state)
                    
#             actions.append((str(moveblock),str(targetblock)))
#             state=copy.deepcopy(temp)
            
#     if moveblock[2] != 0:
        
#         for z in state:
#             k=list(z)
#             if moveblock[0] in k:            
#                 k[1]=0
#                 k[2]=0
#         for y in state:
#             l=tuple(y)            
#         nextstates.append(state)
                
#         actions.append((str(moveblock),'Table'))
#         state=copy.deepcopy(temp)

# print(nextstates)
# print(actions)
