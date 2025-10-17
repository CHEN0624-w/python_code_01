###变量的赋值
###变量引入的基本方法

cars=100
space_in_a_car=4.0
drivers=30
passengers=90
cars_not_driven=cars-drivers
cars_driven=drivers
carpool_capacity=cars_driven*space_in_a_car
average_passengers_per_car=passengers/cars_driven

print("there are",cars,"car available.")
print("There are",drivers,"drivers available.")
print("There will be",cars_not_driven,"empty cars today.")
print("We can transport",carpool_capacity,"people today.")
print("We have",passengers,"to carpool today.")
print("We need to put about",average_passengers_per_car,"in each car.")
#不加引号即可引入已定义的变量

#已定义的变量可叠加
w="This is the left line of…"
e="a string with a right line"
print(w+e)