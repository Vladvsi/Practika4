p = input("Введите цвета которые вы хотите смешать (1. red  2. yellow 3.blue )")
if "yellow" in p and "blue" in p:
    print("Green")
elif "yellow" in p and "red" in p:
    print("Orange")
elif "red" in p and  "blue" in p:
    print("Purple")
else:
    print("Ошибка введите 2 цвета из списка")
