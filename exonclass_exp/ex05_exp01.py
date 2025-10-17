###该项目用于说明f-string这一变量引入方法的用法

#首先定义变量  变量名要记得加引号！！！
name="Chen"

#然后在命令block中引入，以f或者F作为前缀标识，{}作为表达式差值
print(f"my name is{name}")
print(F"my name is{name}!")

#完整语法格式为    f"文本{表达式：宽度，格式说明符}"
#那么聪明的你能够发现，除了以上两种基本的符号，还有一个东西叫格式说明符。它用以说明变量输出的格式。下面我们来一一举例：
#宽度也将在下文中给出解释


#浮点数精度
pi=3.1415926    #将数值赋给变量时不用引号
print(f"Π:{pi:.2f}")    #输出保留两位小数
print(f"Π:{pi:.4f}")    #输出保留四位小数

#千位分隔符
i=1000000
print(f"salary:{i:,}")

#百分比格式
radio=0.856
print(f"完成度：{radio:.1%}")   #保留一位小数

##我靠刚刚光标变粗了，查了一下是进入了读写模式。在这里记录一下，这种情况大部分电脑在键盘上按“insert”键就可以解决了

#显示正负号
p=5
n=-5
print(f"positive:{p}")
print(f"positive:{p:+}")
print(f"negative:{n}")
print(f"negative:{n:+}")
#显示符号仅对正数起效，负数不加“+”也会显示负号

#对齐：
text="python"
#左对齐
print(f"|{text:<10}|")
#右对齐
print(f"|{text:>10}|")
#居中对齐
print(f"|{text:^10}|")
#10并不是特殊符号，而是代表宽度，即：为输出值保留的总字符数。它控制着字段在输出中的最小占用空间。


#综合示例
name = "张三"
age = 25
salary = 15000.5
score = 0.956

print(f"员工信息:\n姓名:\t{name:<8}\n年龄:\t{age:d}\n月薪:\t￥{salary:.2f}\n绩效:\t{score:4.1%}")

#变量的引入可以叠加
types_of_people=10
x=f"There are {types_of_people} types of people."

binary="binary"
do_not="don't"
y=f"Those who know {binary} and those who {do_not}."

print(x)
print(y)

print(f"I said: {x}")
print(f"I also said: {y}")

