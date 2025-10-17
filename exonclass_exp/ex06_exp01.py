###使用占位符引入变量与直接输入相比的优势

hilarious=False
joke_evaluation="Isn't that joke so funny?! {}"

#可重复使用——同样的模板，不同的值
print(joke_evaluation.format(True))
print(joke_evaluation.format(False))

#动态内容——根据条件改变输出
joke="You just earned a secret note."
print(joke)
is_funny=len(joke)>10   #根据笑话长度决定是否好笑
print(joke_evaluation.format(is_funny))

#易于维护。如需修改，只用修改一处（同f-string)

#处理复杂情况，如多个变量（同f-string）
name_1="XiaoMing"
score_1=95
result="{}'s score is {}"
print(result.format(name_1,score_1))

#数据与显示分离。好难懂，此处先不展开。

