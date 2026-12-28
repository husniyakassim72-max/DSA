
def maxCoins(piles):
    piles.sort()

    total = 0
    n = len(piles) // 3

    for i in range(n):
        total += piles[-2 - (2 * i)]

    return total


# Test the code
piles = [2, 4, 1, 2, 7, 8]

print(maxCoins(piles))
