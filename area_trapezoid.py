print("Trapezoid Area Calculator")
base1 = int(input("Enter the first base of the trapezoid in cm: "))
base2 = int(input("Enter the second base of the trapezoid in cm: "))
height = int(input("Enter the height of the trapezoid in cm: ")) 
str_area = (base1 + base2) * height / 2
print("The area of the trapezoid is: " + str(str_area) + " cm^2")