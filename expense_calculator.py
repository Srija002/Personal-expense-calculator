from decimal import Decimal, InvalidOperation

 

def expense_calculator(total_income, money_sent_home, rent, transportation, shopping, food):

    total_expenses = money_sent_home + rent + transportation + food + shopping

    remaining_balance = total_income - total_expenses

    return total_expenses , remaining_balance

 

def get_non_negative_decimal(prompt):

  while True:

    raw_value = input(prompt).strip()

    try:

      value = Decimal(raw_value)

      if value.is_nan() or value.is_infinite():

        print("Invalid input. Please enter a finite number.")

      elif value >= 0:

        return value

      else:

        print("Invalid input. Please enter 0 or a positive amount.")

    except InvalidOperation:

      print("Invalid input. Please enter a valid number.")

 

def output(total_expenses ,remaining_balance ) :

   print("The total expenses are ",total_expenses)

   print("The Remaining balance is ",remaining_balance)

   if remaining_balance >= 10000 :

           print("Yes, The user save 10,000 this month")

   else:

           print("No, The user does not save 10,000 this month")




# Collect all inputs using the function

total_income = get_non_negative_decimal("Enter your total income: ")

money_sent_home = get_non_negative_decimal("Enter the amount you sent to support family: ")

rent = get_non_negative_decimal("Enter your rent: ")

transportation = get_non_negative_decimal("Enter the amount for your transportation: ")

food = get_non_negative_decimal("Enter the amount for your food: ")

shopping = get_non_negative_decimal("Enter the amount for your shopping: ")

total_expenses , remaining_balance = expense_calculator(total_income, money_sent_home, rent, transportation, shopping, food)

output(total_expenses ,remaining_balance )

 

if total_income == 0:

   print("The percentage cannot be calculated since the income is 0")

   

else :

    percent_spent = (total_expenses / total_income)*100

    print("The percent of income spent is ",round(percent_spent, 2))

    if percent_spent > 80 :

     print("Warning !!!. The user's expenses exceed more than 80 percent of his income")