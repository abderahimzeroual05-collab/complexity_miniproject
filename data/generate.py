# Customer: id, x, y, address, time_window [open, close], weight, value
# Depot: id, x, y
# Vehicle: id, capacity, maximum working hours
# Road Edge: from, to, mean travel time, standard deviation (Module F)




import random
import json

random.seed(42)

# addresses
file = open("addresses.txt", "r", encoding="utf-8")
addresses = file.readlines()
file.close()

addresses = [a.strip() for a in addresses if a.strip()]

# customers
n = 20
customers = []

for i in range(n):

    start = random.randint(0, 23)
    close = random.randint(start + 1, 24)

    customer = {
        "id": i + 1,
        "x": random.randint(0, 100),
        "y": random.randint(0, 100),
        "address": random.choice(addresses),
        "time_window": [start, close],
        "weight": random.randint(1, 20),
        "value": random.randint(10, 100)
    }

    customers.append(customer)


# Generate depot
depot = {
    "id": 0,
    "x": 50,
    "y": 50
}


# Generate vehicles
m = 3
vehicles = []

for i in range(m):

    vehicle = {
        "id": i + 1,
        "capacity": random.randint(50, 100),
        "max_working_hours": random.randint(8, 10)
    }

    vehicles.append(vehicle)


# Generate road edges
roads = []

for i in range(n):
    for j in range(i + 1, n):

        if random.random() < 0.5:

            distance = ((customers[i]["x"] - customers[j]["x"]) ** 2 +
                        (customers[i]["y"] - customers[j]["y"]) ** 2) ** 0.5

            road = {
                "from": customers[i]["id"],
                "to": customers[j]["id"],
                "mean_travel_time": int(distance),
                "std_deviation": random.randint(1, 5)
            }

            roads.append(road)


# Create instance
instance = {
    "customers": customers,
    "depots": [depot],
    "vehicles": vehicles,
    "roads": roads
}


# Save JSON file
file = open("instance.json", "w", encoding="utf-8")
json.dump(instance, file, indent=4, ensure_ascii=False)
file.close()

print("Instance generated successfully!")