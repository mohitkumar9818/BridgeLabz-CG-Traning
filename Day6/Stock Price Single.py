prices = [70, 15, 50, 30, 65, 40]

min_price = prices[0]
best_buy = prices[0]
best_sell = prices[0]
best_profit = 0

for price in prices[1:]:
    profit = price - min_price
    if profit > best_profit:
        best_profit = profit
        best_buy = min_price
        best_sell = price

    # Update buy price only after checking today's sell profit
    if price < min_price:
        min_price = price

print(f"Best Trade Profit: Rs {best_profit} (Buy @ Rs {best_buy}, Sell @ Rs {best_sell})")