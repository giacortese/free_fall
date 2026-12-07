# Time for an object to free fall from a given height
import math
gravity = 9.81
height = 10
time = math.sqrt(2* height/gravity)
time_round = round(time, 2)
print("A stone dropped from ", height, "m hits the ground in ", time_round, " s")
