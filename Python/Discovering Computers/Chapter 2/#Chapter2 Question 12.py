#Chapter2 Question 12

# Stock Transaction Program
#   Last month, Joe purchased some stock in Acme Software, Inc. Here are the details of the purchase:
#   •  The number of shares that Joe purchased was 2,000.
#   •  When Joe purchased the stock, he paid $40.00 per share.
#   •  Joe paid his stockbroker a commission that amounted to 3 percent of the amount he paid for the stock.

#   Two weeks later, Joe sold the stock. Here are the details of the sale:
#   •  The number of shares that Joe sold was 2,000.
#   •  He sold the stock for $42.75 per share.
#   •  He paid his stockbroker another commission that amounted to 3 percent of the amount he received for the stock.

#   Write a program that displays the following information:
#   •  The amount of money Joe paid for the stock.
#   •  The amount of commission Joe paid his broker when he bought the stock.
#   •  The amount for which Joe sold the stock.
#   •  The amount of commission Joe paid his broker when he sold the stock.
#   •  Display the amount of money that Joe had left when he sold the stock and paid his broker (both times). 
#       If this amount is positive, then Joe made a profit. If the amount is negative, then Joe lost money.

number_of_shares_bought = 2000
init_share_price = 40.00
broker_commision_rate = 3
share_price_sold_at = 42.75


total_amount_spent = number_of_shares_bought * init_share_price
broker_commission_paid_before_sale = (total_amount_spent * (broker_commision_rate / 100))

profit_from_share_sale = number_of_shares_bought * share_price_sold_at
broker_commission_paid_after_sale = (profit_from_share_sale * (broker_commision_rate / 100))


money_left = profit_from_share_sale - (broker_commission_paid_after_sale + broker_commission_paid_before_sale)

print(f"Joe bought {number_of_shares_bought} Acme Software shares at, R {init_share_price:.2f}, per share.")
print(f"Joe then sold it at, R {share_price_sold_at} per  share, therefore the profit from the sale was, R {profit_from_share_sale:.2f}")
print(f"Joe paid his broker, R {broker_commission_paid_before_sale:.2f} before the sale and another, R {broker_commission_paid_after_sale:.2f} after the sale.")
print(f"Joe now has made, R {money_left:.2f} from his endevor with Amce Software.")