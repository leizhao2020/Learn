# -*- coding: utf-8 -*-
"""
Created on Sun Jan 24 11:57:23 2021

@author: zhaoz
"""
from collections import deque
def bfs2(graph, start, goal):
    """
    finds a shortest path in undirected `graph` between `start` and `goal`. 
    If no path is found, returns `None`
    """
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
    return None  # no path found. not strictly needed

if __name__ == '__main__':
   graph={(5, 5, 0, 0, 1): [(5, 4, 0, 1, -1), (5, 3, 0, 2, -1), (4, 4, 1, 1, -1), (5, 4, 0, 1, -1), (5, 3, 0, 2, -1), (4, 4, 1, 1, -1)], (5, 4, 0, 1, -1): [(5, 5, 0, 0, 1)], (5, 3, 0, 2, -1): [(5, 4, 0, 1, 1), (5, 5, 0, 0, 1)], (4, 4, 1, 1, -1): [(5, 4, 0, 1, 1), (5, 5, 0, 0, 1)], (5, 4, 0, 1, 1): [(5, 3, 0, 2, -1), (4, 4, 1, 1, -1), (5, 2, 0, 3, -1)], (5, 2, 0, 3, -1): [(5, 3, 0, 2, 1), (5, 4, 0, 1, 1)], (5, 3, 0, 2, 1): [(5, 2, 0, 3, -1), (5, 1, 0, 4, -1), (3, 3, 2, 2, -1)], (5, 1, 0, 4, -1): [(5, 2, 0, 3, 1), (5, 3, 0, 2, 1)], (3, 3, 2, 2, -1): [(4, 4, 1, 1, 1), (5, 3, 0, 2, 1)], (5, 2, 0, 3, 1): [(5, 1, 0, 4, -1), (5, 0, 0, 5, -1)], (4, 4, 1, 1, 1): [(3, 3, 2, 2, -1)], (5, 0, 0, 5, -1): [(5, 1, 0, 4, 1), (5, 2, 0, 3, 1)], (5, 1, 0, 4, 1): [(5, 0, 0, 5, -1)]}
   path = bfs2(graph, (5,5,0,0,1), (0,0,5,5,-1))
   if path:
       print(path)
   else:
       print('no path found')