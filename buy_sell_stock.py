
def maxProfit(prices):
    minimum = prices[0]
    profit = 0

    for i in range(1, len(prices)):
        if prices[i] < minimum:
            minimum = prices[i]

        else:
            profit = max(profit, prices[i] - minimum)

    return profit


# Main program
prices = [7, 1, 5, 3, 6, 4]

result = maxProfit(prices)

print("Maximum Profit:", result)
