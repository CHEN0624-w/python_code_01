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
print("first line\nsecond line\nthird line\n")
    #在print函数之间空的行数不同
print("hello")
print("world\n")

print("hello")
print("world"),print("\n")

print("hello")
print("world")
print("\n")
    #可以发现明显第一种少空了一行。可能原因是print（）的默认结尾字符是“\n”，后两种都单开了一个新函数，在“\n”后还有一个默认存在的空行。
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

#补充注释的方法（不属于转义字符，没有\）
#单行注释：无限数个“#”
#多行注释：'''
#            内容
#        '''（可替换为双引号）
#但在赋值语句中，"""  """用于创建多行字符串(同样可替换）
'''fat cat'''
"""fat cat"""

ball="""fat
      cat"""
stick='''thin
 cat'''
print(ball)
print(stick)