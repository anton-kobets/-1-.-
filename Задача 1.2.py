price = float(input("Введіть вартість покупки: "))
discount_percent = float(input("Введіть знижку у відсотках: "))

discount_amount = price * discount_percent / 100
final_price = price - discount_amount

print(f"Сума знижки: {discount_amount:.2f}")
print(f"Підсумкова вартість: {final_price:.2f}")