---
data: 2025-09-22
tags:
  - python
aliases:
  - python
---

#### 变量

```python
name = "sss"  
​  
number = 123
```
#### 变量转换
```python
str() 
int()  
float()
 # 知道其变量的类型
name = "itheima"  
print(type(name))
```

#### 字符串
1. 常见表示

```python
name = "itheima"  
​  
name = 'itheima'  
​  
name = """ itheima"""
```

2. 字符串转义

  转义字符取消效用

```python
name = "/itheima/"
```

3. 拼接字符串

```python
num = 11  
​  
print("name"+"is"+str(num))
```

#### 格式化
1. 来实现拼接2种方式

```python
name = "xiaoming"  
​  
score = 123  
​  
print("the %d of score is %s"%(score,name))  
​  
print(f"the {score} of score is {name}")
```

2. 格式化精度

```python
num = 11.0  
​  
print(f"the number is %2.3f"%num)
```
#### 数据的输入

input 获取的数据永远都是字符串类型

​  
```python
num = int(input("please input the number"))  
```
​ 
#### 判断逻辑 bool

```python
flag = True  
​  
flag = False
```

#### 判断

##### if elif else
```python

if int(input("please input the number")) >= 0:  
​  
    print(f"the number is positive")  
​  
elif int(input("please input the number")) < 0:  
​  
   print(f"the number is negative")  
​  
else :  
​  
    printf("the number is equal to zero")
```

#### 随机数

```python
import random  
​  
num = random.randint(1,100)
```

#### 循环

1. while

```python
while i<100 :  
​  
print("s")  
​  
i+=1
```

2. for

```python
name = "itheima"  
​  
for x in name :  
​  
print(x)
```

3. range 3种

```python
for x in range(10) # 0 1 2 3 4 5 6 7 8 9  
​  
for x in range(1,10)  #1 2 3 4 5 6 7 8 9  
​  
for x in range(1,10,2)  #1 3 5 7 9  
​  
```
​

#### for 循环嵌套
```python

,end = '' 可以不换行

99乘法表

for i in range(1,10):  
    for j in range(1,i+1):  
        print(f"{i}*{j} = {i*j}  ",end ='')  
    print()

continue break
```

### 函数
```python

def add(x,y):  
​  
    result = x + y  
​  
print(f"the result is {result}")
```

2. 函数的返回值

```python
def add(a,b):  
​  
   result = a+b  
​  
   return result  
​  
r = add(1,2)  
​  
print(r)
```

#### None类型

```python
def sayhello():  
​  
   print("hello")  
​  
result = sayhello()  
​  
print(f"{result}")  
​  
print(f"type(result)") #<class 'NoneType'>
```

1.声明无效意义的变量

```python
name = None
```

2.函数无返回值时

```python
return None
```

3.if判断

```python
if not result:
```

#### 函数的说明文档

```python
def add(x,y):  
​  
  """  
​  
  :param x : 解释参数  
​  
  :param y:  
​  
  :return: 返回值  
​  
  """  
​  
   result = x+ y  
​  
   return result  
r = add(1,2)  
print(f"{r}")
```

### 数据容器

list[],tuple(),str,set{},dict{key:value}

1.  List

```python
my_List=[1,2,3]  
​  
print(my_List[0])  
​  
print(my_List[1])  
print(my_List[-1]) #从末尾开始排(倒序取出)

```
#### List方法

```python
my_List = [1,2,3]  
#追加一个元素  
my_List.append(2)  
#追加一个容器  
my_List.extend([1,2,3])  
#在下标处插入指定的元素  
my_List.insert(1,"itheima")  
#删除所有指定下标的元素  
del my_List[0]  
#删除所有指定下标的元素  
my_List.pop(1)  
#删除第一个匹配项  
my_List.remove("元素")  
```
#### 清空元素  
```python
my_List.clear()  
#统计元素出现次数  
my_List.count("元素")  
#查找元素下标  
my_List.index("元素")  
#统计容器内有多少元素  
len = len(my_List)  
```


#### List遍历
```python

index = 0  
​  
my_List = [1,2,3]  
​  
while index < len(my_List):  
​  
   element = my_List[index]  
​  
  index++  
​  
for element in my_List :  
​  
  print(element)
```

#### 元组tuple(不可篡改)

```python
t1 = (1,2,3,4,5,6,7)  
index1 = t1.index(2)  
count = t1.count(1)  
len = t1.len()  
```
#### tuple遍历  
```python
index = 0  
while index < t1.len():  
   t1[index]  
   index += 1  
for element in t1:  
   print(f"{element}")  
```
 

#### String

```python
str = "adf"  
index = str.index("a")  
s2 = s1.replace("a","d")  
s3 = s2.split(" ")  
s4 = s3.strip(" ") # 去除首尾的空格  
count = s3.count("1") #统计字符的数量  
len = s3.length()
```

#### 切片
```python

s = "addf"  
​  
s2 = s[::-1] #倒序字符串  
​  
s3 = s[1:3:2] 
```

#### 集合（去重）

不支持下标访问,去重

```python
   my_set =  {"abc","ghf","ghj"}  
    ​  
    my_empty_set = set()  
    ​  
    my_set.add("opl")  
    ​  
    my_set.remove("opl")  
    ​  
    my_set.pop() #随机取出一个元素  
    ​  
    my_set.clear()  
    ​  
    set1 = {1,2,3}  
    ​  
    set2 = {1,5,6}  
    ​  
    set3 = set1.difference(set2) #{2,3} 从set1中取出set1和set2的交集  
    ​  
    set3 = set1.difference_update(set2) #消除set1中set1和set2的交集  
    ​  
    set3 = set1.union(set2) # 合并和去重  
    ​  
    len = len(set1)   
    ​  
    #遍历  
    set1 = {1,2,3}  
    ​  
    for element in set1 :  
       print(f"{element}")
```
    

![集合](file://D:\develop\python\python%20markdown%20notebook\images\%E9%9B%86%E5%90%88.png?lastModify=1761139230)

#### 字典
**key不能重复，key不能为字典,不支持下标索引**
```python
# 定义
{key:value,key:value}
my_dict = {"Wang":99,"Li":66,"Ling":77}
my_dict1 = {}
my_dict2 = dict()
# 不允许重复,新的会覆盖老的
# 无下标索引
score = my_dict["Wang"] 
# key和value可以为任意数据类型（key不为字典）
#嵌套
stu_score_dict = {
"Wang":{
"Chinese":77,
"English":88,
},"Li":{
"Chinese":66,
"English":88}
}
```
2. 操作
```python
# 更新
my_dict["key"] = value
# 删除元素
my_dict.pop("key)
# 清空元素
my_dict.clear()
# 获取全部的key
keys = my_dict.keys()
```
3. 遍历
```python
my_dict = {"Wang":11,"Li":222}
keys = my_dict.keys()
# 方式1
for key in keys:
   printf("%s\n"%key)
# 方式2
for key in my_dict :
   printf("%s\n"%key)
len(my_dict)
```

![字典|48](D:\develop\markdown-note\python大数据\images\字典)
#### 数据容器总结

|           | 列表      | 元组       | 字符串   | 集合   | 字典          |
| :-------- | ------- | -------- | ----- | ---- | ----------- |
| 元素数量      | 多个      | 多个       | 多个    | 多个   | 多个          |
| 元素类型      | 任意      | 任意       | 字符    | 任意   | Key:value   |
| 下标索引      | 支持      | 支持       | 支持    | 不支持  | 不支持         |
| 重复元素      | 支持      | 支持       | 支持    | 不支持  | 不支持         |
| 可修改性      | 支持      | 不支持      | 不支持   | 支持   | 支持          |
| 数据有序      | Yes     | Yes      | Yes   | No   | No          |
| 使用场景      | 可修改，可重复 | 不可修改，可重复 | 多个字符  | 不可重复 | key找value   |
|           | {}      | ()       | ""/'' | []   | {key:value} |
| while循环支持 | Yes     | Yes      | Yes   | No   | No          |
##### 通用操作
len()
max()
min()
###### 1. 类型转换
list()
tuple()
str()
set()
无字典的转换
###### 2.排序
排序结果是list
sorted(my_list)
反向排序(my_list,reverse=true)
### 函数进阶
1. 多个返回值
 ```python
 def test_return():
   return 1,2
x,y = test_return()

 ```
 2. 多个传参方式
 ```python
 # 1.按顺序
 def user_info(name,age,gender):
    print(f"name={name},age={age},gender={gender}")
# 2.关键字传参
 def user_info2(name,age,gender):
    print(f"name={name},age={age},gender={gender}")
user_info2(name="Li",age=15,gender='男') # key = value
# 不按照固定顺序
user_info2(age=15,gender='男',name="Wang")
# 3.缺省参数
 def user_info3(name,age,gender='男') #有默认参数
# 4.不定长参数
 def user_info(*args): # *args合并为一个元组tuple
 def user_info(**kwargs): # **args合并为一个字典dict,传入时需key:value形式
 ```
 3. 函数作为参数传递
```python
def test_func(compute):
  result = compute(1,2) #逻辑的传递
def compute(x,y):
  return x+y

```
#### lambda函数
   **def 函数名 传入参数 ：函数体(.....)**
   **lambda 传入参数 ：函数体(......)**
   ```python
   def test_func(compute):
     result = compute(1,2)
     print(result)
  test_func(lambda x,y : x+y) 
   ```
### 文件操作
#### 文件读出
**1.open(name,mode,encoding)**
*name：文件名字符串*
*mode:文件访问模式*
*encoding:编码格式*
1. mode:文件访问模式
r : 只读。
w:用于写入
a:追加文件内容
```python
# 打开文件
open("D:/code/scpteam1","r",encoding="UTF-8")
```

**2.读操作**
 文件对象.read(num)
 num表示数据长度（bytes),`num==nill`,则读取所有数据
  文件对象.readlines(),读取文件列表的所有行并封装到列表中list
  文件对象.readline(),读取文件列表的所有行并封装到列表中list
 ```python
 f = open("D:/code/scpteam1","r",encoding="UTF-8") #file对象
 f.read(10) #读取前10字节
 f.read()
 print(f"{f.read()}")
 lines = f.readlines()
 print(f"{lines},{type(lines)}")
 line1 = f.readline()
 line2 = f.readline()
 ```
 for循环读取
 ```python
 for line in open("D:/code","r",encoding="UTF-8")
     printf(f"{line}")
 ```
close() 关闭文件对象,防止文件占用
```python
f = open("D:/code","r")
time.sleep(2000)
f.close()
```
with open 语法
```python
with open("D:/code","r",encoding="UTF-8") as f:
   for line in f:
      printf(f"每一行数据：{line}") #执行完语句块后自动关闭文件
```
#### 文件写入
```python
f = open("D:/test.txt","w",encoding="UTF-8")
f.write("Hello world!")
f.flush() #刷新,从缓冲区中
f.close() #关闭前会从缓冲区中读出数据=flush()
```
#### 文件追加
```python
f = open("D:/test.txt","a",encoding="UTF-8")
f.write("itheima\n")
f.flush()
f.close()
```
#### 拷贝文件
```python
fr = open("D:/test.txt","r",encoding="UTF-8")
FW = OPEN("D:/bill.txt","w",encoding="UTF-8")
for line in fr:
   line = line.strip() #跳过开始结尾的空格 
   if line.split(",")[-1] == "测试"：
       continue;
   fw.write(line) #\n消失
   fw.write("\n")
fr.close()
fw.close()
```
### 异常
#### 相关语法
  1. 捕获相关异常：
  try:
  except:
   ```python
   try:
     open("D:/abc.txt","r",encoding="UTF-8")
   except:
     open("D:/abc.txt","w",encoding="UTF-8")
   ```

2. 捕获指定的异常：
try:
catch NameError as e:
```python
try:
  print(name)
except NameError as e:
  print(e)
```

3. 捕获多个异常：
try:
catch (NameError,...) as e: 用元组来包装异常
```python
try:
  print(name)
except (NameError,ZeroDivisionError) as e:
  print(f"{e}")
  
```
 4. 捕获所有异常：
 ```python
 try:
    f= open()
except Exception as e:
   print(f)
 ```
  5. 异常else
     try:
     except:
     else: 没有异常时执行的代码
  ```python
  try:
    open()
except Exception as e:
   print("Hello")
else:
  print("")
  ```
6. finally
  try:
  catch:
  finally: 无论有无异常都执行该代码块,用于资源的关闭
  ```python
  try:
  except:
  else:
  finally:
  
  ```
#### 异常传递性
异常能在方法间传递
   ```python
   def func1():
     print(num)
   def func2():
   try: func1()
   except Exception as e:
   ```
### 模块
 模块=python文件(类，函数，变量)
 工具包
#### 相关语法
1. 导入
from 模块名 import [模块|类|变量|函数|* ] as 别名
```python
import time #导入time的模块
time.sleep(10000)

```
方法
```python
from time import sleep
sleep(1000)
```
*
```python
from time import *
 sleep(5)
```
别名
```python
import time as t
t.sleep(5)
```
#### 自定义模块

1. 先建.py文件，再写函数
  my_modle1.py文件
  ```python
  def test(a,b):
   print(a+b)
  ```
  test.py
  ```python
  import my_model1
  my_model1.test(1,2)
  ``` 
  2. 自定义模块测试test,防止import导入时打印出来
  my_model1.py
  ```python
  def test(a,b):
    print(a+b)
 if __name__ == '__main__': 
    test(1,2)
    # 里面放测试文件,不是本文件时进不来,import导入不能进去
    
  ```
  test.py
  ```python
  from my_model1 import test
  
  ```
### 自定义包
管理各个模块
文件夹 -> my_modle1,my_model2   _init_.py 
方式1:直接import
```python
# import 包名.模块名
import my_package.my_modle1 ## 需写包名
from my_package import my_model1 ## 直接写模块名
```
方式2:在_init_.py文件中添加__all__ = []
```python
# _init.py_
__all__ =[my_model1]
# test.py
from my_package import *(控制*号)
 # 只导入model1
```
![[包.png]]
#### 安装第三方包
  1.  pip程序
   win+R+cmd : pip install 包名
   网速慢
   pip install -i 网址
   2. python编译器右下角的选择解释器中选择+号添加包
   ![[第三方包.png]]
   

---
### 数据可视化

 