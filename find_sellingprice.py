def calculate_selling_price(discount_percentage, mrp):
  discount = discount_percentage / 100
  selling_price = mrp * (1 - discount)
  return selling_price

print(calculate_selling_price(48, 599.48))
