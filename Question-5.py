# Module 4 - Question 5: Calculate the Area of a Circle using Classes and Objects

import math

class cse:
    def mech(self, r):
        return math.pi * r * r

r = float(input("Enter the radius of the circle: "))
obj = cse()
area = obj.mech(r)
print("Area of circle =", round(area, 2))
