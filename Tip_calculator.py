# My_tip_calculator
def tip_calc(tip_perc, bill):
    return tip_perc * bill

tip_perc = float(input('Enter tip percentage (%): '))
bill = float(input('Enter bill amount ($): '))

tip_amount = tip_calc(tip_perc / 100, bill)
total_amount = bill + tip_amount

print(f'Tip amount: {tip_amount:.2f}')
print(f'Total amount: {total_amount:.2f}')