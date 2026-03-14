"""
数据结构的定义：简单来说就是数据是怎么组织，怎么存，怎么用的
或者说是数据之间是什么关系，数据放在哪里怎么存，我们怎么操作这些数据

数据结构的意义是什么，就为了提高效率，方便我们生活


算法和数据结构的关系：算法是怎么处理数据，而数据结构是如何存放数据
"""

#python中的内置结构
#list 列表
a = [10,20,30]
b = [1,"hello",3.14]
#特点是什么：有顺序，可以修改，可以放不同类型的数据
#加
a.append(40)#默认加末尾
# print(a)
# 取第一个元素
# print(a[0])
# 修改第二个元素
a[0]=99
# print(a)



#tuple元组
c = (10,20,30)
#特点  有顺序  不能随便改   可以存放不同类型的数据
#为什么要去设计一个不能改的东西？  目前我觉得是为了不让别人改



#dict字典
student = {
    "name" : "tom",
    "age" :18,
    "score":95
}
#键值对    键对应值  像字典一样查一个词语的意思
#取值
print(student["name"])
#修改数值
student["age"] = 20
print(student["age"])
#加一项
student["gender"] = "male"

#set集合
# d = {1,2,3,4}
# 特点  元素不重复    没有固定顺序      适合做去重  判断某元素在不在里面
d = {1,2,2,2,2,2,3}
print(d)
#重复项就会在结果被去掉
#交并集合

k = {1,2,3}
l = {3,4,5}
#交集
jiao =k&l
print(jiao)
#并集
bing =k|l
print(bing)


#str字符串
f = "hello"
#特点  有顺序  一般不能直接修改某个字符   常用来储存文本
#取第一个字符
print(f[0])


"""
变量    循环    条件    函数
变量  存东西
条件   做判断
循环  做重复的事
函数  用来把一段功能打包

'='的意思在python中的意思是赋值而不是数学里面的等于
"""

#条件 if
age = 18

if age >= 18:
    print("你已经成年了")
#if  else
age = 16
if age >= 18:
    print("成年")
else:
    print("未成年")
#if else  elif
score = 85
if score >= 90:
    print("优秀")
elif score >= 60:
    print("及格")
else:
    print("不及格")

#for循环
for i in range(5):
    print("hello")
#while 循环
i = 0
while i<5:
    print(i)
    i = i + 1

#区别  for 用于知道重复多少次时就很好用
#while 知道满足条件就继续时很好用


#函数

def add(a,b):
    return a + b
reslut =add(3,5)    #调用函数
print(reslut)

#练习
# def check(l):
#     for i in l:
#         print(i)
#
# list1 = [1,2,3,4,5,6,7,8]
# check(list1)

#找最大值，最小值

def check(listt):
    max_val = listt[0]
    min_val = listt[0]
    for x in listt:
        if x > max_val:
            max_val = x
        if x < min_val:
            min_val = x
    print(max_val)
    print(min_val)
lst = [5, 2, 9, 1, 7]
check(lst)

#用字典统计字符串中每个字符出现的字数
# st = "7sK9pR2x"

def count_chars(s):
    d = {}
    for ch in s:
        if ch in d:
            d[ch] += 1
        else:
            d[ch] = 1
    return d
text = "apple"
result = count_chars(text)
print("统计结果是：", result)





