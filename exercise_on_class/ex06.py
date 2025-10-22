###变量引入——占位符的使用

hilarious=False     #定义了一个变量，值为False（布尔类型）
joke_evaluation="Isn't that joke so funny?! {}"   #定义了一个字符串。其中包含一个{}，这是占位符，稍后可以用.format()方法替换成其他内容

print(joke_evaluation.format(hilarious))        #使用.format(hilarious)将hilarious的值False填入字符串{}的位置
#与直接输入的区别？  详见ex06_exp01

#不提前定义变量也可使用
print("Mary has a little lamb.")
print("Its fleece was white as {}.".format('snow'))
print("Its fleece was white as {}.".format(10))