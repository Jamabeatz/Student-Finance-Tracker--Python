
import matplotlib.pyplot as plt


# Convert an amount into monthly spending
def monthly(amount, frequency):

    if frequency == "week" or frequency == "weekly":
        return amount * 52 / 12

    elif frequency == "month" or frequency == "monthly":
        return amount

    elif frequency == "year" or frequency == "yearly":
        return amount / 12


# Ask for a valid amount
def get_amount():

    while True:
        try:
            amount = float(input("Enter amount (£): "))

            if amount >= 0 and amount != float("inf"):
                return amount

            else:
                print("Please enter a valid positive amount.")

        except ValueError:
            print("Invalid input. Please enter a number.")


# Ask for a valid frequency
def get_frequency():

    while True:
        frequency = input("Weekly, monthly or yearly: ").lower().strip()

        if frequency in ["week", "weekly", "month", "monthly", "year", "yearly"]:
            return frequency

        else:
            print("Invalid frequency. Please try again.")


# Start program
print("STUDENT FINANCE TRACKER")
print("-----------------------")

# Income
print("\nINCOME")

income = get_amount()
income_frequency = get_frequency()

monthly_income = monthly(income, income_frequency)


# Expense categories
categories = [
    "Rent",
    "Groceries",
    "Transport",
    "Entertainment",
    "Subscriptions",
    "Shopping",
    "Other"
]

expenses = {}

print("\nEXPENSES")
print("Enter 0 if you don't spend anything in a category.")


# Get spending for each category
for category in categories:

    print(f"\n{category}")

    amount = get_amount()

    if amount == 0:
        expenses[category] = 0

    else:
        frequency = get_frequency()
        expenses[category] = monthly(amount, frequency)


# Calculate total expenses
total_expenses = 0

for amount in expenses.values():
    total_expenses += amount

remaining = monthly_income - total_expenses


# Display monthly summary
print("\n-----------------------")
print("MONTHLY SUMMARY")
print("-----------------------")

print(f"Monthly income: £{monthly_income:.2f}")
print(f"Monthly expenses: £{total_expenses:.2f}")
print(f"Money remaining: £{remaining:.2f}")


# Display category spending
print("\nSPENDING BREAKDOWN")

for category in expenses:
    print(f"{category}: £{expenses[category]:.2f}")


# Prepare data for pie chart
labels = []
values = []

for category in expenses:

    if expenses[category] > 0:
        labels.append(category)
        values.append(expenses[category])


# Display pie chart
if total_expenses > 0:

    plt.figure(figsize=(8, 8))

    plt.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Monthly Spending Breakdown")
    plt.axis("equal")
    plt.show()

else:
    print("\nNo expenses entered, so no pie chart to display.")
