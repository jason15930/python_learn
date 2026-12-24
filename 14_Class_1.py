class Class1:
    variable = 'abc' #類別變數
    def method(): #方法(函式)
        print('method in Class1')
print('obj1')
obj1 = Class1()
print(f'obj1 access Class1\'s variable: obj1.variable = {obj1.variable}') #使用物件的類別變數
# obj1.method() #TypeError: Class1.method() takes 0 positional arguments but 1 was given
# 物件在使用函式時，會將自己傳入函式當第一個參數
Class1.method() #無參數函式只能用類別名稱來呼叫

class Class2:
    variable = 'ABC'
    def method(self): #用self接物件當參數
        print(f'method in Class2, own variable: {self.variable}') #不是取得類別內的變數，而是建立物件後，物件的類別變數
        print(f'type(self) = {type(self)}') #查看物件的型態(<class '__main__.Class2'>)
print('obj2')
obj2 = Class2()
obj2.method() #同Class2.method(obj2)

class Class3:
    def __init__(self): #類別方法(函式)，只要呼叫類別或建立物件就會執行，參數必須加
        print('Class3 init method')
print('obj3')
obj3 = Class3()

class Class4:
    variable1='abc' #類別變數，可用類別名稱直接存取
    def __init__(self):
        self.variable1 = 'ABC' #實例變數，建立物件才能透過物件存取
print('obj4')
obj4 = Class4()
print(f'obj4.variable1 = {obj4.variable1}') #實例變數
print(f'Class4.variable1 = {Class4.variable1}') #類別變數
print(f'Class4().variable1 = {Class4().variable1}') #實例變數

class Class5:
    def __init__(self, parameter): #類別方法帶入其他參數
        self.variable = parameter #用參數設實例變數
print('obj5')
obj5 = Class5('abc')
print(f'obj5.variable = {obj5.variable}')

#封裝: 將類別變數設定成private讓物件需要用其他方法設值/取值
class Class6:
    __pirvate_variable='can\'t access' #class內宣告無法取得的變數，開頭用兩個底線__
    def __private_function(): #class內宣告無法取得的函式，開頭用兩個底線__，module函式沒辦法用
        print('function can\'t access')
    def set_private_variable(self, parameter): #設置private變數
        self.__pirvate_variable = parameter
    def get_private_variable(self): #取得private變數
        return self.__pirvate_variable
print('obj6')
obj6 = Class6()
# print(obj6.__pirvate_variable) #AttributeError
# print(obj6.__private_function()) #AttributeError
print(f'obj6.get_private_variable() = {obj6.get_private_variable()}')
obj6.set_private_variable('changeing private variable')
print(f'obj6.get_private_variable() after obj6.set_private_variable: {obj6.get_private_variable()}')

from Class_Import import Class1 as import_class1 #import 外部class
print('obj7')
obj7 = import_class1()
obj7.method()

#繼承
class Class7(): #先建立父類別
    variable1 = 'abc'
    variable2 = 'ABC'
    def __init__(self):
        print('Class7 class method')
    def method(self):
        print('method in Class7')
    def method2(self, parameter):
        print(f'method2 to be super, pass a parameter: {parameter}')
class Class8(Class7):#在()內填入父類別的名稱
    def __init__(self): #未建立類別方法時，會使用父類別的類別方法
        print('Class8 __init__ class method')
    #     super().__init__() #函式內使用父類別的類別方法
    def method2(self, parameter): #複寫override，將父類別原有的方法改寫成新的
        print('Class8 method2 super father\'s method ↓')
        super().method() #函式內使用父類別的方法
        super().method2(parameter)
print('obj8')
obj8 = Class8()
print(f"obj8.variable1 = {obj8.variable1}") #使用父類別方法
obj8.method() #子類別物件用父類別方法
obj8.method2('aaa')

class Class9(Class8):
    pass #pass為空操作，表示在此類別中做，也可以寫進判斷式/迴圈/函式
print('obj9')
obj9 = Class9()
obj9.method() #繼承的父類別也有繼承，可以使用祖父類別的屬性和方法

class Class10(Class2, Class9):
    pass
print('obj10')
obj10 = Class10()
obj10.method() #兩個父類別有同名方法，會執行第一個被繼承(最左邊)的類別的方法，而忽略後面的方法
print(f'Class10.__mro__ = {Class10.__mro__}') #查看方法解析順序

