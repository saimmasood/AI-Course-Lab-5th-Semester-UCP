# Graph representation

graph = {
    'S': [('A', 3), ('C', 2), ('D', 2)],
    'A': [],
    'B': [('E', 2)],
    'C': [('F', 1)],
    'D': [('B', 3), ('G', 8)],
    'E': [('G', 2)],
    'F': [('E', 0), ('G', 4)],
    'G': []
}

# Heuristic values

Heuristic = {
    'S': 20,
    'A': 18,
    'C': 16,
    'D': 14,
    'B': 10,
    'E': 9,
    'F': 10,
    'G': 0
}


# A* Search Function

def A_star(startingNode, goal, myGraph):

    cost = 0

    path = [startingNode]

    visited = []

    queue = [cost, path]

    while queue:

        index = 0
        minIndex = 0

        while index < len(queue):

            currentNode = Heuristic[queue[minIndex + 1][-1]] + queue[minIndex]

            nextNode = Heuristic[queue[index + 1][-1]] + queue[index]

            if currentNode > nextNode:
                minIndex = index

            index = index + 2

        cost = queue.pop(minIndex)

        path = queue.pop(minIndex)

        last_visited = path[-1]

        if last_visited not in visited:

            visited.append(last_visited)

        # Goal test

        if last_visited == goal:

            print("Order of nodes added to the explored set:", visited)

            path.append(cost)

            return path

        # Expand neighbours

        for child, edgeCost in myGraph[last_visited]:

            newPath = list(path)

            newPath.append(child)

            queue.append(cost + edgeCost)

            queue.append(newPath)


# Run the algorithm

print(A_star('S', 'G', graph))