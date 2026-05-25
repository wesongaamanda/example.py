# Get inputs
days = int(input("Enter number of rental days: "))
cost = float(input("Enter cost per day: "))
weekend = input("Includes weekend? (yes/no): ").lower()

# Calculate base cost
base_cost = days * cost

# Apply discount if needed
if weekend == "yes":
    total_cost = base_cost * 0.9
    print(f"Total cost with 10% discount: ${total_cost:.2f}")
else:
    print(f"Total cost: ${base_cost:.2f}")