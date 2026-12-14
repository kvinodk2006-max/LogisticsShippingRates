
# Shipping Cost Calculator

weight = float(input("Enter package weight in kg: "))
rate = float(input("Enter shipping rate per kg in USD: "))

shipping_cost = weight * rate

print("Total Shipping Cost: $", shipping_cost)
