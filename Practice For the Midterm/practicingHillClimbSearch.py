MyGraph = {
    'A': ['B', 'C'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'E'],
    'D': ['B', 'E', 'F'],
    'E': ['C', 'D', 'F'],
    'F': ['D', 'E'],
}


HeuristicVales = {
    'A': 25,
    'B': 8,
    'C': 20,
    'D': 6,
    'E': 12,
    'F': 0,
}


def HillCLimb(start, goal):

    node = start

    while True:

        if node == goal:
            print("Goal Found")
            return

        min = node

        neighbours = MyGraph[node]

        for n in neighbours:

            if HeuristicVales[n] < HeuristicVales[min]:
                min = n

        if min == node:
            print("Max Point...")
            return

        node = min