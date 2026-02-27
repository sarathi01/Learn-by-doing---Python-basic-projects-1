print("/// Basic Weather System ///")

temp = input("Enter temperature (°C): ")
humidity = input("Enter humidity (%): ")
wind = input("Enter wind speed (km/h): ")

if temp.isdigit() and humidity.isdigit() and wind.isdigit():
    temp = int(temp)
    humidity = int(humidity)
    wind = int(wind)

    if temp > 35 and humidity > 70:
        print("Extreme Heat Warning")

    elif temp > 30:
        print("Hot Day")

    elif 15 <= temp <= 30:
        print("Pleasant Weather")

    elif temp < 15 and wind > 20:
        print("Windy Cold")

    elif temp < 15:
        print("Cold Day")

    else:
        print("Weather condition unclear")

else:
    print("Invalid data entered")