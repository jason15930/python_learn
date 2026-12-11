def function1(): #建立函式
    print('Message in function1') #函式內容
function1() #呼叫函式

def function2(parameter): #傳入參數
    print(f'Message in function2 with parameter: {parameter}')
function2('abc')
#可以在參數後面加: Type，讓使用者可以看到預期型態的參數，但不影響其他型態的傳入

def function3(parameter = 'default'): #給參數預設值
    print(f'Message in function2 with parameter: {parameter}')
function3()
#若有多個參數，若前面一個帶預設值，後面的參數也必須要有預設值，呼叫的時候才不會有空','的問題(function(, ' '))

def function4(parameter1, parameter2):
    print(f'Message in function2 with parameter: {parameter1} and {parameter2}')
function4(parameter2='abc', parameter1='123') #多參數傳入關鍵字
#若相對位置已經有參數傳入，就不能用該位置的關鍵字(function4('abc', parameter1='123') 會報錯)
#若前面的參數傳入有用關鍵字，後面的參數傳入就要用關鍵字傳入

def function5(): #設置回傳值
    return 'Message return from function3'
print(f'Call function3 with return mwssage: {function5()}')
#可以在函式名()後面加-> Tpye，讓使用者知道此參數預期會回傳的型態，但不保證是該型態

def function6(): #兩個回傳值
    return 'first return message', 'second return message'
print(f'Function4 has two return values: {function6()}') #回傳值會以集合元素回傳


import Function_Import #引入外部檔案，外部檔案名稱開頭不可為數字
Function_Import.function1() #呼叫外部檔案的函式

from Function_Import import function2, function3 #引入指定的函式，用*可以引入全部
function2() #被引入的指定的函式可直接呼叫，若有其他同名函式，就會把前面的同名函式回收
function3()

from Function_Import import function1 as other_function1 #若有名稱重複，可以給引入的函式別名
function1() #不會影響到原有的同名函式
other_function1() #呼叫使用別名
print(f'Function_Import.function1 is other_function1 = {Function_Import.function1 is other_function1}')
#別名和檔案.函式會指向同一個函式

#變數範圍
def function7():
    variable1 = 1
    global variable2 #宣告此變數為全域變數，使函式外部也可以取得此變數
    variable2 = 2
    print(f'In function7 variable1 = {variable1}, variable2 = {variable2}')
variable1 = 3
variable2 = 4
function7()
print(f'In main variable1 = {variable1}, variable2 = {variable2}')
#只有variable2會被函式改值

#*參數與**參數(*arg(argument) / **kwarg(keyword arg))
def function8(*parameter):
    print(f'Function8 get parameter: {parameter}')
function8(1)