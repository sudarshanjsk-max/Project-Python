# temperature conversion program
unit = input("enter the unit (c for celsius or f for fahrenheit): ")
temp=float(input("enter the temperature: "))
if unit == "C" :
    temp= round(temp * 9 / 5 + 32 , 1)
    print(f"the temperature in farenheit is {temp}°farenheit")
elif unit == "F" :
    temp= round((temp - 32) * 5 / 9 , 1)
    print(f"the temperature in celsius is {temp}°celsius")
else:
    print(f"the unit {unit} is not valid")
