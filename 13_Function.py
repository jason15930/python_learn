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

#module: 在外部.py檔案建立function供其他檔案使用
import Function_Import #引入外部檔案，外部檔案名稱開頭不可為數字
Function_Import.function1() #呼叫外部檔案的函式

import Function_Import as my_outside_funtion #給外部檔案取別名
my_outside_funtion.function1()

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
def function8(*parameter): #*arg:參數會以tuple傳入，可一次傳入多個參數
    print(f'Function8 get parameter: {parameter}')
function8(1) #傳入一個參數也會變tuple型態，會顯示(1,)
function8(1, 2, 3)
function8(*['a', 'b', 'c']) #參數傳入list要在前面加*，若沒加*會被當作元素看待([1, 2, 3],)

def function9(*parameter1, parameter2): #*arg後面可以再加參數，但不能是*arg
    print(f'Function9 get parameter: {parameter1} and {parameter2}')
function9(1, 2, 3, parameter2='aa') #有*arg要傳入參數時，後面要傳入的參數必須含key

def function10(**parameter): #**kwarg:參數會以dict傳入，可一次傳入多個參數
    print(f'Function10 get parameter: {parameter}')
function10(a=1, b=2) #傳入參數需要是key=value
function10(**{'a':11, 'b':22}) #參數傳入dict要在前面加**

def function11(parameter1, **parameter2): #用**kwarg當參數後，後面就不能再加入參數，前面仍然可以有參數
    print(f'Function11 get parameter: {parameter1} and {parameter2}')
function11(a='aa', b='bb', parameter1=123, c='cc') #除了參數的key，其他任何key都會算**kwarg的


print(f'this file\'s __name__ = {__name__}')
import Function_Import_name_eq_main