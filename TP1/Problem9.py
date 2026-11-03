def electricity_bill(kwh):
    if kwh >= 0:
        if kwh <= min(kwh, 50):
            return int(kwh * 480 + 2000 + 0.1 * (kwh * 480 + 2000))
        elif (kwh-50) <= min(max(kwh-50, 0), 150):
            return int(50 * 480 + (kwh - 50) * 610 + 2000 + 0.1 * (50 * 480 + (kwh - 50) * 610 + 2000))
        elif (kwh-150) <= max(kwh-150, 0):
            return int(50 * 480 + 100 * 610 + (kwh - 150) * 730 + 2000 + 0.1 * (50 * 480 + 100 * 610 + (kwh - 150) * 730 + 2000))
    else:
        return None

def convert_to_usd(riel):
    if riel >= 0:
        return round(riel / 4100, 2)
    else:
        return None
    
for kwh in [0, 35, 50, 120, 200, 350]:
    print(f"{kwh:6} kWh -> {electricity_bill(kwh):10,} riel (= {convert_to_usd(electricity_bill(kwh)):6,.2f} USD)")

print()
print("Ask USER for their monthly consumption:")
user_kwh = int(input("Please Enter your consumption: "))
print(f"{user_kwh:6} kWh -> {electricity_bill(user_kwh):10,} riel (= {convert_to_usd(electricity_bill(user_kwh)):6,.2f} USD)")