# 宣告/設值
int_var=123
float_var=12.3
str_var='abc'
bool_var=True
char_var='a'
#輸出
print(int_var) #直接輸出
print("str_var = %s" %str_var) #格式化輸出
print(f"int_var = {int_var}") #格式化輸出2
print(f'顯示大括號{{}}') #格式化輸出2顯示{}
#改值
str_var = 'ABC'
print(f"str_var = {str_var}")
str_var = 'abc''ABC' #字串分開沒有+也會算相接
print(f"str_var = {str_var}")
#連續宣告
a,b,c,=12, 'ab', False
print(f'a = {a}, b = {b}, c = {c}')
del a,b,c #刪除變數
# print(f'a = {a}, b = {b}, c = {c}') #a, b, c已被刪除
#type()
print(f"type(float_var) : {type(float_var)}")
print(f"type(char_var) : {type(char_var)}") #python沒有char型別
print(f"type(type(int_var)) : {type(type(int_var))}") #type裡面可以放任何東西
print(f"type(print('',end='')) : {type(print('',end=''))}")
str_var = 5
print(f"type(str_var) = 5 : {type(str_var)}") #改值後會自動改型別
str_var = 'aaa'

print(f"str(bool_var) = {str(bool_var)}") #強制轉型
print(f"type(str(bool_var)) : {type(str(bool_var))}")
print(f"int_var+float_var = {int_var+float_var}") #自動轉型
print(f"bool_var+int_var = {bool_var+int_var}") #布林自動轉數值，True轉1, False轉0
print(f"int_var+str_var: TypeError") #數值和字串無法相加
