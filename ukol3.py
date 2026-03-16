circle_1 = {"x": 0, "y": 0, "r": 2}
circle_2 = {"x": 3, "y": 0, "r": 1}
import matplotlib.pyplot as plt
import math


fig, ax = plt.subplots()  # připravení okna pro vykreslení

circle = plt.Circle((0, 0), 2, fill=False, color="blue")  # vytvoření kružnice
ax.add_patch(circle)  # přidání kružnice do okna

ax.set_aspect("equal")  # nastavení stejného poměru os, aby kružnice vypadala jako kruh
plt.show()  # zobrazení okna s kružnicí

def vzdalenost_stredu(circle_1, circle_2):
    return math.sqrt((circle_2[0]-circle_1[0])**2 + (circle_2[1]-circle_1[1])**2)

def has_intersection(circle_1, circle_2):
