# -*- coding: utf-8 -*-
"""
Created on Sun Feb 14 12:01:20 2021

@author: zhaoz
"""

index = 0
one_move_cubes = set()
two_move_cubes = set()
cubes_on_table = {}
start={'A': ['t', 0, 'n'], 'B': ['A', 1, 'n'], 'C': ['B', 2, 'y'], 'D': ['t', 0, 'n'], 'E': ['D', 1, 'n'], 'F': ['E', 2, 'y'], 'G': ['t', 0, 'n'], 'H': ['G', 1, 'n'], 'I': ['H', 2, 'y']}
goal={'H': ['t', 0, 'n'], 'E': ['H', 1, 'n'], 'F': ['E', 2, 'n'], 'A': ['F', 3, 'n'], 'C': ['A', 4, 'y'], 'B': ['t', 0, 'n'], 'D': ['B', 1, 'y'], 'G': ['t', 0, 'n'], 'I': ['G', 1, 'y']}
for i,j in start.items():
    if j[0] == 't':
        cubes_on_table[index] = i
    index += 1
print(cubes_on_table)


for index in cubes_on_table:
    cube = cubes_on_table[index]
    if cube[1] != goal_config[index][1]:
        one_move_cubes.add(cube)

    index_of_current_cube = cube[0]
    while True:
    if config[index_of_current_cube][0] == -1:
    break
# check if cube is a block that must be moved once
if config[index_of_current_cube][1] != goal_config[index_of_current_cube][1]:
    one_move_cubes.add(config[index_of_current_cube])
    else:
# check if cube has  a block that must be moved once somewhere below it
index_of_cube_bellow = config[index_of_current_cube][1]
while True:
    if config[index_of_cube_bellow] in one_move_cubes:
    one_move_cubes.add(config[index_of_current_cube])
    break
elif config[index_of_cube_bellow][1] == -1:
    break
index_of_cube_bellow = config[index_of_cube_bellow][1]

# check if cube  must be moved twice
index_of_cube_bellow = config[index_of_current_cube][1]
if config[index_of_cube_bellow] in one_move_cubes or config[index_of_cube_bellow] in two_move_cubes:
    two_move_cubes.add(config[index_of_current_cube])
    one_move_cubes.discard(config[index_of_current_cube])

# check if cube has  a block that must be moved twice somewhere below it
index_of_cube_bellow = config[index_of_cube_bellow][1]
while True:

if config[index_of_cube_bellow] in two_move_cubes:
two_move_cubes.add(config[index_of_current_cube])
break
elif config[index_of_cube_bellow][1] == -1:
break
index_of_cube_bellow = config[index_of_cube_bellow][1]

index_of_current_cube = config[index_of_current_cube][0]
return len(one_move_cubes) * 2 + len(two_move_cubes) * 4