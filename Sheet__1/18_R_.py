
N = int(input())

# 1 year = 365 days
years = N // 365
N = N % 365

# 1 month = 30 days
months = N // 30
days = N % 30

print(years, "years")
print(months, "months")
print(days, "days")
