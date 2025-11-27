def circle_area(radius):
    area = 3.14 * radius * radius
    return area

r = float(input("Enter radius of the circle :"))

area = circle_area(r)
print("Radius :",r)
print("Area of Circle :",area)
