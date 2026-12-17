# -*- coding: utf-8 -*-
"""
Created on Fri Mar 19 10:52:00 2021

@author: zhaoz
"""
import time

start=time.time()
new_monster_1 = {'size': 'large', 'color': 'black', 'covering': 'fur', 'foot-type': 'paw', 'leg-count': 1, 'arm-count': 3, 'eye-count': 2, 'horn-count': 0, 'lays-eggs': True, 'has-wings': True, 'has_gills': True, 'has-tail': True}
new_monster_2 = {'size': 'tiny', 'color': 'red', 'covering': 'scales', 'foot-type': 'none', 'leg-count': 0, 'arm-count': 8, 'eye-count': 8, 'horn-count': 2, 'lays-eggs': False, 'has-wings': False, 'has_gills': False, 'has-tail': False}
new_monster_3 = {'size': 'large', 'color': 'gray', 'covering': 'fur', 'foot-type': 'foot', 'leg-count': 1, 'arm-count': 3, 'eye-count': 2, 'horn-count': 0, 'lays-eggs': True, 'has-wings': True, 'has_gills': False, 'has-tail': False}

new_monster_4 = {'size': 'small', 'color': 'black', 'covering': 'scales', 'foot-type': 'paw', 'leg-count': 2, 'arm-count': 4, 'eye-count': 2, 'horn-count': 0, 'lays-eggs': True, 'has-wings': True, 'has_gills': False, 'has-tail': False}



values = list(new_monster_4.values())
print(values)
score = 12
        
        
        
if values[0] != 'huge' and values[0] != 'large':
    if values[0] == 'tiny' or values[0] == 'medium':
        score -= 4
    else:
        score -= 3
        
            
if values[1] != 'black' and values[1] != 'white':
    if values[1] in 'blue, red, gray, purple':
        score -= 2
    # else:
        # score -= 1
if values[1] == 'white':
    score += 1        
if values[2] != 'fur':
    score -= 4
        
if values[3] != 'paw' and values[3] != 'foot':
    if values[3] == 'none' or values[3] == 'talon':
        score -= 2
    # else:
    #     score -= 1
        
# if values[4] > 2:
#     score -= 1
if values[4] == 0:
    score -= 2
            
        
if values[5] > 4:
    score -= 1
if values[6] > 2:
    score -= 1
if values[7] > 0:
    score -= 1
if not values[8]:
    score -= 1
if not values[9]:
    score -= 2
    
    
print(score)

end=time.time()

print(end-start)