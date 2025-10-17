###变量引入方法——f-string
###变量的赋予（不仅可以是数字）

name = 'Zed A.Shaw' #将字符串赋给变量需要加引号
age = 35 #not a lie
height = 74 #inches
weight = 180 #lbs
eyes = 'Blue'
teeth = 'White'
hair = 'Brown'

#在定义变量的block中更改变量名称，会弹出相应按键使后文所有变量均改变.而在下面的命令block中修改则不会弹出。

print(f"Let's talk about {name}.")
print(f"He's {height} inches tall.")
print(f"He's {weight} pounds heavy.")
print("Actually that's not too heavy.")
print(f"He's got {eyes} eyes and {hair} hair.")
print(f"His teeth are usually{teeth} depending on the coffee.")

#This line id tricky,try to get it exactly right
total = age + height + weight
print(f"If I add {age},{height},and {weight} I get {total}.")

#以上变量引入方式称之为f-string，为Python3.6+推荐方法，将在ex05_exp01中详细展开



