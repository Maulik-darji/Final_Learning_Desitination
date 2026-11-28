# Graph using Adjacency Matrix

# Number of vertices

# Create a 4 x 4 matrix filled with 0
graph = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

# Add edges
# A = 0
# B = 1
# C = 2
# D = 3

graph[0][1] = 1
graph[1][0] = 1

graph[0][2] = 1
graph[2][0] = 1

graph[1][3] = 1
graph[3][1] = 1

graph[2][3] = 1
graph[3][2] = 1


# Print the adjacency matrix

print("Adjacency Matrix:")

for row in graph:
    print(row)