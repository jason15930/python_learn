import math

#整數int
# print(dir(int)) #用dir()列出數值型態的可用方法
print(f'bin(123) = {bin(123)}') #回傳數值的二進位字串(0b1____)
print(f'oct(123) = {oct(123)}') #回傳數值的八進位字串(0o___)
print(f'hex(123) = {hex(123)}') #回傳數值的十六進位字串(0x1____)
print(f'divmod(123, 4) = {divmod(123, 4)}') #回傳a/b的商和餘數(divmod(a,b) = (商, 餘))

#浮點數float
print(f'round(1.23, 1) = {round(1.23, 1)}') #回傳a四捨五入到第b(整數)位(round(a,b))
print(f'{0.125.as_integer_ratio()}')
#回傳數值的分子與分母(->(分子, 分母))，因為電腦是用二進制作運算，所以回傳的分母會是2的n次方的數字
#運算邏輯->n/2^0 + n/2^1 + n/2^2 + ... + n/2^n

#數值通用
print(f'abs(-1.23) = {abs(-1.23)}') #回傳數值取絕對值的結果
print(f'pow(3.1, 4.1) = {pow(3.1, 4.1)}') #回傳a的b次方的結果(pow(a,b))
print(f'max(1.1, 2.2, 3.3) = {max(1.1, 2.2, 3.3)}') #回傳傳入數值中最大的值
print(f'min(1.1, 2.2, 3.3) = {min(1.1, 2.2, 3.3)}') #回傳傳入數值中最小的值

#使用math
print(f'math.pi = {math.pi}') #圓周率
print(f'math.e = {math.e}') #自然常數
print(f'math.tau = {math.tau}') #2被圓周率
print(f'math.inf = {math.inf}') #正無限大
print(f'math.nan = {math.nan}') #非數值
print(f'math.sqrt(34.567) = {math.sqrt(34.567)}') #平方根
print(f'math.ceil(34.12) = {math.ceil(34.12)}') #無條件進位
print(f'math.floor(34.567) = {math.floor(34.567)}') #無條件捨去
print(f'math.factorial(6) = {math.factorial(6)}') #階乘，n!
print(f'math.gcd(12, 30) = {math.gcd(12, 30)}') #最大公因數
print(f'math.lcm(12, 30) = {math.lcm(12, 30)}') #最小公倍數
print(f'math.radians(30) = {math.radians(30)}') #角度轉換，度轉徑度
print(f'math.degrees(math.pi/6) = {math.degrees(math.pi/6)}') #角度轉換，徑度轉度
print(f'math.sin(math.radians(30)) = {math.sin(math.radians(30))}') #正弦
print(f'math.cos(math.radians(30)) = {math.cos(math.radians(30))}') #餘弦
print(f'math.tan(math.radians(30)) = {math.tan(math.radians(30))}') #正切
print(f'math.asin(0.5) = {math.asin(0.5)}') #反正弦
print(f'math.acos(0.5) = {math.acos(0.5)}') #反餘弦
print(f'math.atan(0.5) = {math.atan(0.5)}') #反正切
print(f'math.log(pow(math.e, 3)) = {math.log(pow(math.e, 3))}') #自然對數(底數e)
print(f'math.log10(100)) = {math.log10(100)}') #以2為底的對數
print(f'math.log2(16)) = {math.log2(16)}') #以2為底的對數
print(f'math.exp(2) = {math.exp(2)}') #e的n次方
print(f'math.hypot(3, 4) = {math.hypot(3, 4)}') #計算三直角三角形的斜邊
print(f'math.dist((1, 2), (10, 20)) = {math.dist((1, 2), (10, 20))}') #兩點的距離

#字串str
str1='aabbccAABBCC'
print(f'str1[3] = {str1[3]}') #字串索引
print(f'str1[1::2] = {str1[1::2]}') #字串切片
print(f'len(str1) = {len(str1)}') #回傳字串長度
print(f'str1.find(\'A\') = {str1.find('A')}') #回傳字串中第一次出現指定字串的索引值
print(f'str1.rfind(\'A\') = {str1.rfind('A')}') #回傳字串中最後一次出現指定字串的索引值
print(f'str1.index(\'A\') = {str1.index('A')}') #回傳字串中第一次出現指定字串的索引值
print(f'str1.capitalize() = {str1.capitalize()}') #回傳將字串第一個字轉大寫後的結果
print(f'str1.upper() = {str1.upper()}') #回傳將字串全部轉小寫後的結果
print(f'str1.lower() = {str1.lower()}') #回傳將字串全部轉小寫後的結果
print(f'str1.isdigit() = {str1.isdigit()}') #回傳此字串是否為正整數值，-和.被當作符號
print(f'str1.isalpha() = {str1.isalpha()}') #回傳此字串是否全部為文字(中文字也是True)
print(f'str1.count(\'a\') = {str1.count('a')}') #回傳此字串出現指定字串的次數
print(f'str1.replace(\'BB\', \'R\') = {str1.replace('BB', 'R')}') #回傳以此字串將找到的字串用欲取代字串取代後的結果
print(f'str1.center(20, "-") = {str1.center(20, "-")}') #回傳用指定長度將字串至中於指定字串內
print(f'str1.endswith(\'C\') = {str1.endswith('C')}') #回傳次字串是否以指定字串結尾
print(f'str1.startswith(\'C\') = {str1.startswith('C')}') #回傳次字串是否以指定字串開始
print(f'str1.split(\'A\') = {str1.split('A')}') #回傳以指定字串分割字串後的list
print(f'\'       a     a      \'.strip() = {'       a     a      '.strip()}') #回傳將字串開頭的空白字元移除後的結果
print(f'\'aa\'.join(\'123\') = {'aa'.join('123')}') #回傳將字串接到每一個集合元素之間的字串
# print(dir(str))

