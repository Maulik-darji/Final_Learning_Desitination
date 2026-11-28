graph = {
    1: [2, 3],
    2: [1, 4], 
    3: [1, 4], 
    4: [2, 3]
}
#Graph syntax is same as that of dict
"""
graph = {
    key: value
}
"""

for x in graph:
    print(x, "->", graph[x])
