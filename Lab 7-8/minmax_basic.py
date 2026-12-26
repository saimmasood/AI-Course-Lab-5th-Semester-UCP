def minimax(values, isMax):
    if len(values) == 1:
        return values[0]

    new_values = []

    for i in range(0, len(values), 2):
        if isMax:
            new_values.append(max(values[i], values[i + 1]))
        else:
            new_values.append(min(values[i], values[i + 1]))

    print(new_values)

    return minimax(new_values, not isMax)


values = [-1, 4, 2, 6, -3, -5, 0, 7]

print('Best value for the root:', minimax(values, True))