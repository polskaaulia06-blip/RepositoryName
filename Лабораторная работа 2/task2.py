salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен

capital = 0

current_spend = spend

for month in range(1, months + 1):
    if current_spend > salary:
        deficit = current_spend - salary
        capital += deficit
    current_spend = current_spend * (1 + increase)

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов: {round(capital)}")
