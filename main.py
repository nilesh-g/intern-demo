import arithmetic as ar
import geometry as geo

print("Hello, World!")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

ar.add(num1, num2)
ar.subtract(num1, num2)

ar.multiply(num1, num2)
ar.divide(num1, num2)

len = int(input("Enter length: "))
br = int(input("Enter breadth: ")) 
geo.calc_rect_area(len, br)
geo.calc_rect_perimeter(len, br)
