fio = "Иванов Иван Иванович"

parts = fio.split() # разедляет строку на части по пробелам

for part in parts: # перебирает каждую часть 
    print(part)
result = "|".join(parts) # join() соед части через указанный разделитель
print(result)
