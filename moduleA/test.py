import json
import random
import time
import matplotlib.pyplot as plt
from moduleA import *


file = open("../data/instance.json", "r", encoding="utf-8")
data = json.load(file)
file.close()

customers = data["customers"]

points = [[c["x"], c["y"], c["id"]] for c in customers]

orders = [
    {
        "id": c["id"],
        "deadline": c["time_window"][1],
        "weight": c["weight"],
        "value": c["value"]
    }
    for c in customers
]



def A1():

    start = time.perf_counter()
    distance, pair = ClosestPair(points)
    elapsed = (time.perf_counter() - start) * 1000

    print("\n--- A1: Closest Pair ---")
    print("Customers:", pair[0][2], "and", pair[1][2])
    print("Coordinates:", pair[0][:2], "and", pair[1][:2])
    print("Distance:", distance)
    print("Execution time:", round(elapsed, 4), "ms")


def A2():

    start = time.perf_counter()
    distance, pair = bruteforce(points)
    elapsed = (time.perf_counter() - start) * 1000

    print("\n--- A2: Brute Force ---")
    print("Customers:", pair[0][2], "and", pair[1][2])
    print("Coordinates:", pair[0][:2], "and", pair[1][:2])
    print("Distance:", distance)
    print("Execution time:", round(elapsed, 4), "ms")



def A3():
    thresholds = [1, 5, 10, 20, 50, 100]

    print("\n--- A3: Sorting Comparison ---")
    print("Threshold | Merge Sort (ms) | Quick Sort (ms)")
    print("-----------------------------------------------")

    for t in thresholds:

        arr = orders.copy()
        start = time.perf_counter()
        mergesort(arr, "deadline", t)
        merge_time = (time.perf_counter() - start) * 1000

        arr = orders.copy()
        start = time.perf_counter()
        quicksort(arr, "deadline", t)
        quick_time = (time.perf_counter() - start) * 1000

        print(f"{t:^9} | {merge_time:^15.4f} | {quick_time:^14.4f}")



def A4():
    print("\n--- A4: Count Inversions ---")

    key = input("Choose key (id / x / y): ").strip()


    # Generate a random delivery route
    route = customers.copy()
    random.shuffle(route)

    print("\nDelivery route:")
    print([c["id"] for c in route])

    sorted_route, inversions = count_inversions(route, key)

    print("\nSorted by", key, ":")
    print([c["id"] for c in sorted_route])

    print("Number of inversions:", inversions)


    # Runtime experiment
    choice = input("\nPlot runtime for n = 10^3 to 10^6? (y/n): ")

    if choice.lower() == "y":

        sizes = [10**3, 10**4, 10**5, 10**6]
        times = []

        print("\n--- A4: Runtime Analysis ---")

        for n in sizes:

            arr = [
                {"x": x}
                for x in random.sample(range(n * 10), n)
            ]

            start = time.perf_counter()
            count_inversions(arr, "x")
            elapsed = time.perf_counter() - start

            times.append(elapsed)

            print(f"n = {n}, time = {elapsed:.4f} seconds")

        # Theoretical n log n
        theoretical = [
            times[0] * (n * (n.bit_length() - 1)) /
            (sizes[0] * (sizes[0].bit_length() - 1))
            for n in sizes
        ]

        plt.plot(sizes, times, marker="o", label="Measured runtime")
        plt.plot(sizes, theoretical, marker="x", label="n log n")

        plt.xscale("log")
        plt.yscale("log")
        plt.xlabel("Input size (n)")
        plt.ylabel("Runtime (seconds)")
        plt.title("A4 - Inversion Counting Runtime")
        plt.legend()
        plt.grid()
        plt.show()



while True:

    print("\n========== MODULE A ==========")
    print("1. A1 - Closest Pair (Divide and Conquer)")
    print("2. A2 - Closest Pair (Brute Force)")
    print("3. A3 - Sorting Comparison")
    print("4. A4 - Count Inversions")
    print("0. Exit")
    print("==============================")

    choice = input("Choose an option: ")

    if choice == "1":
        A1()

    elif choice == "2":
        A2()

    elif choice == "3":
        A3()

    elif choice == "4":
        A4()

    elif choice == "0":
        print("Exiting Module A...")
        break

    else:
        print("Invalid choice. Try again.")
