import heapq
# Heuristic function
# node: (x_position, y_position)
# use manhattan distance to compute heuristic
def heuristic(node, goal):
    # these are (x_position, y_position) of each node
    positions = {
    'A': (0, 0), 'B': (1, 1), 'C': (0, 2), 'D': (2, 1),
    'E': (3, 1), 'F': (1, 3), 'Z': (4, 2)
    } 
    
      


#YOUR WORK HERE
# by using these x,y positions compute the h value of ‘node’
# In other words, compute the Manhattan distance between ‘node’ and ‘goal’
# return the h value

def trace_path(came_from, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
        path.reverse()
    return path
# Example graph (dictionary of dictionaries)
# show the cost of each link
# node: {neighbor:cost, ...} means the cost of node->neighbor
graph = {
'A': {'B': 4, 'C': 2},
'B': {'A': 4, 'D': 5, 'E': 12},
'C': {'A': 2, 'F': 10},
'D': {'B': 5, 'E': 3},
'E': {'B': 12, 'D': 3, 'Z': 5},
'F': {'C': 10, 'Z': 16},
'Z': {'E': 5, 'F': 16}
}
start = 'A'
goal = 'Z'
# Priority queue: (f_score, node)
open_list = [(0, start)]
# dictionary structure
# {'B': 'A', 'c':'A'} means 'B' is expanded from 'A' and
# 'C' is expanded from 'A'
came_from = {}
# stores the g value for each node
g_score = {start: 0}
# stores the f value for each node
f_score = {start: heuristic(start, goal)}
4
while open_list:
    current_f_score, current = heapq.heappop(open_list)
    if current == goal:
        path=trace_path(came_from, current)
    break

# [12 pts]
# YOUR WORK HERE
# for every neighbor of node current
# compute g value
# compute h value (use heuristic function)
# insert (neighbor, current node) in ‘came_from’ dict: meaning current node is the parent of neighbor.
# insert the neighbor into open_list queue by doing
# heapq.heappush(open_list, (f_score[neighbor], neighbor))

if path:
    print(f"Shortest path from {start} to {goal}: {path}")
else:
    print(f"No path found from {start} to {goal}.")