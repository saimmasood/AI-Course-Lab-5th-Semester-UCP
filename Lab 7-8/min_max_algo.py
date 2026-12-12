<<<<<<< HEAD

# minimax algo code with the handling of jsut one un ceratin not with single children

def minMax(leafs, isMax):

    if len(leafs) == 1:
        return leafs[0]

    newLeafs = []
    nextLevel = []

    temp = ()
    length = len(leafs)
    i = 0

    while i < length:

        if (length - i) != 1:
            
            temp = temp + (leafs[i],)
            #temp.append(leafs[i])
            i += 1

            temp = temp + (leafs[i],)
            #temp.append(leafs[i])
            i += 1

            newLeafs.append(temp)
            temp = ()

        else:
            newLeafs[-1] = newLeafs[-1] + (leafs[i],)
            break
            

    for i in range(0,len(newLeafs)):

        if isMax:
            nextLevel.append(max(newLeafs[i]))
        else:
            nextLevel.append(min(newLeafs[i]))

    print(nextLevel)
    print()

    return minMax(nextLevel, not isMax)


values = [-1, 4, 2, 6, -3, -5, 0, 7, 9]
=======

# minimax algo code with the handling of jsut one un ceratin not with single children

def minMax(leafs, isMax):

    if len(leafs) == 1:
        return leafs[0]

    newLeafs = []
    nextLevel = []

    temp = ()
    length = len(leafs)
    i = 0

    while i < length:

        if (length - i) != 1:
            
            temp = temp + (leafs[i],)
            #temp.append(leafs[i])
            i += 1

            temp = temp + (leafs[i],)
            #temp.append(leafs[i])
            i += 1

            newLeafs.append(temp)
            temp = ()

        else:
            newLeafs[-1] = newLeafs[-1] + (leafs[i],)
            break
            

    for i in range(0,len(newLeafs)):

        if isMax:
            nextLevel.append(max(newLeafs[i]))
        else:
            nextLevel.append(min(newLeafs[i]))

    print(nextLevel)
    print()

    return minMax(nextLevel, not isMax)


values = [-1, 4, 2, 6, -3, -5, 0, 7, 9]
>>>>>>> 5a8d79a (added the lab 7 folder)
print('Best value for the root:', minMax(values, True))