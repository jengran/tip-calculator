print("Tip Calculator")

bill = float(input("Enter the bill amount: $"))
tip_percent = float(input("Enter the tip percentage (e.g. 15, 20, 25): "))
people = int(input("How many people are splitting the bill?: "))

tip_amount = bill * (tip_percent / 100)
total = bill + tip_amount
per_person = total / people

print("\n--- Your Bill ---")
print("Bill amount: $", round(bill, 2))
print("Tip amount: $", round(tip_amount, 2))
print("Total: $", round(total, 2))
print("Each person pays: $", round(per_person, 2))
