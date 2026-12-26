

def Alpha_Beta(depth, index, isMax, scores, alpha, beta):
    if depth == 3:
        return scores[index]
    if isMax:                              
        best = -1000
        for i in range(0, 2):
            value = Alpha_Beta(depth + 1, index * 2 + i, False, scores, alpha, beta)
            best = max(best, value)         # MAX keeps the bigger value
            alpha = max(alpha, best)        # update alpha
            if beta <= alpha:               # MIN above will never allow this
                print('prune at MAX node', index, 'on depth', depth,
                      '| alpha =', alpha, 'beta =', beta)
                break                       # skip the remaining child
        return best
    else:                                   # MIN player
        best = 1000
        for i in range(0, 2):
            value = Alpha_Beta(depth + 1, index * 2 + i, True, scores, alpha, beta)
            best = min(best, value)         # MIN keeps the smaller value
            beta = min(beta, best)          # update beta
            if beta <= alpha:               # MAX above will never allow this
                print('prune at MIN node', index, 'on depth', depth,
                      '| alpha =', alpha, 'beta =', beta)
                break
        return best
# leaf node values, from left to right
scores = [-3, -2, 4, 5, 2, -6, 9, 7]
# initial alpha and beta values
alpha = -1000
beta = 1000
print('Optimal Value is:', Alpha_Beta(0, 0, True, scores, alpha, beta))



















def Alpha_Beta(depth, index, isMax, scores, alpha, beta):

    if depth == 3:
        return scores[index]

    if isMax:
        best = float('-inf')

        for i in range(0, 2):

            value = Alpha_Beta(
                depth + 1,
                index * 2 + i,
                False,
                scores,
                alpha,
                beta
            )

            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:
                print('Prune at MAX node:', index)
                break

        return best

    else:
        best = float('inf')

        for i in range(0, 2):

            value = Alpha_Beta(
                depth + 1,
                index * 2 + i,
                True,
                scores,
                alpha,
                beta
            )

            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                print('Prune at MIN node:', index)
                break

        return best


scores = [-3, -2, 4, 5, 2, -6, 9, 7]

alpha = float('-inf')
beta = float('inf')

print('Optimal Value is:', Alpha_Beta(0, 0, True, scores, alpha, beta))
