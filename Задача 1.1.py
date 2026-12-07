total_seconds = int(input("Введіть час у секундах: "))

minutes = total_seconds // 60
seconds = total_seconds % 60

print(f"{total_seconds} с = {minutes} хв {seconds} с")