import json
import random
import time
import matplotlib.pyplot as plt
from moduleB import *


file = open("../data/instance.json", "r", encoding="utf-8")
data = json.load(file)
file.close()

customers = data["customers"]

slots = [ [ c["time_window"][0],c["time_window"][1] ] for c in customers ]

def B1():
    max_nonoverlapping = interval_scheduling(slots)
    print("....")


'''
{
            "id": 1,
            "x": 3,
            "y": 94,
            "address": "60, Rue El Boustane",
            "time_window": [
                20,
                21
            ],
            "weight": 8,
            "value": 38
        }
'''
