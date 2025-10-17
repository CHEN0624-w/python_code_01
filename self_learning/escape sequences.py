###该项目用于说明转义字符的种类和用法

#无特殊意义，只是为了打印特殊符号
#backslash 反斜杠
print("This is backslash \\")
print("This is backslash \\\\")
print("This is backslash \\\\\\")
#打印数量是斜杠数量的一半
print(r"This is backslash \\")  #原始字符串：字符串前加“r”意为忽略转义字符
#single quote 单引号
print("This is single quote /'")
#double quote 双引号
print('This is double quote /"')

#代表键盘按键
#换行符
print("first line\nsecond line\nthird line")
#制表符
print("name:\tChen XiQiao")
print("age:\t18")
print("salary:\t0")
#回车符
print("Hello\rworld")   #即回退到一行的开始，前面所有字符会被覆盖
#退格符
print("Hello\bworld")   #即回退到上一个字符前，上一个字符将被覆盖

#基本用不着的东西
#换页符：   \f
#八进制值：  \ooo
#十六进制值： \xhh
#Unicode字符： \uXXXX      我也不知道干嘛的