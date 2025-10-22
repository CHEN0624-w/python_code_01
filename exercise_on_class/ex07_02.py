###print()参数
#print()函数的默认完整语法：print(*objects,sep=' ',end='\n',file=sys.stdout,flush=False)


#   *objects —— 要打印的内容
# 打印单个值
print("Hello")
# 打印多个值（用逗号分隔，输出时值间默认为空格）
print("Hello", "World", 123, [1, 2, 3])     # 输出：Hello World 123 [1, 2, 3]



#   sep —— 分隔符。指定多个参数之间的分隔字符（默认为空格）
# 默认分隔符（空格）
print("Apple", "Banana", "Orange")      # 输出：Apple Banana Orange
# 自定义分隔符
print("Apple", "Banana", "Orange", sep=', ')    # 输出：Apple, Banana, Orange
print("2023", "10", "17", sep='/')              # 输出：2023/10/17
print("a", "b", "c", sep=' -> ')                # 输出：a -> b -> c
print("Python", "is", "fun", sep='')            # 输出：Pythonisfun（无分隔）
print("\n\n")


#   end —— 控制print（）函数在输出完内容后要添加的结尾字符
#默认结尾字符：print（）输出完后的结尾字符默认为换行.无论两个print（）在不在同一行。
end1="C"
end2="h"
end3="e"
end4="e"
end5="s"
end6="e"
end7="B"
end8="u"
end9="r"
end10="g"
end11="e"
end12="r"

print(end1+end2+end3+end4+end5+end6)
print(end7+end8+end9+end10+end11+end12,"\n")

print(end1+end2+end3+end4+end5+end6)
print(end7+end8+end9+end10+end11+end12),print("\n")

print(end1+end2+end3+end4+end5+end6)
print(end7+end8+end9+end10+end11+end12)
print("\n")


print(end1+end2+end3+end4+end5+end6),print(end7+end8+end9+end10+end11+end12)

#自定义结束符
print(end1+end2+end3+end4+end5+end6,end=' ')
print(end7+end8+end9+end10+end11+end12)     #以空格结尾，不换行

print("Loading", end='...')  # 以...结束
print("Done")                # 输出：Loading...Done

print("No newline", end='')  # 什么都不加
print("Continue")            # 输出：No newlineContinue

#但其实end也可以作为变量名.print()函数的变量名要求详见ex07_02_exp01
end="001"
print(end)


#   file —— 输出目标。指定输出到文件而不是屏幕（没学，未解锁使用，暂时不敢运行QAQ）
'''
 输出到文件
#with open('output.txt', 'w') as f:
    #print("Hello File", file=f)
    #print("This goes to file", file=f)

# 输出到错误流
#import sys
#print("This is an error", file=sys.stderr)
'''


#   flush —— 强制刷新：控制是否立即刷新输出缓冲区(也没学嘻嘻)
import time

# 默认情况（缓冲）
print("Loading", end='')
for i in range(5):
    time.sleep(1)
    print(".", end='')  # 可能会一起显示
print("Done")

# 使用 flush=True（立即显示）
print("Loading", end='', flush=False)
for i in range(5):
    time.sleep(1)
    print(".", end='', flush=True)  # 立即显示每个点。可能是Pycharm本身的问题导致此处效果不明显
print("Done")





