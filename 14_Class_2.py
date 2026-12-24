from abc import ABC, abstractmethod
#abstractmethod放在abc.py檔案中，abc: Abstract Base Classes 
class Class1(ABC):#繼承ABC可以讓此類別變成抽象類別
    @abstractmethod #需import abstractmethod才可使用
    def method(self):
        print('abstract') #抽象方法可以有內容，但因為無法持接建立物件，所以比較常用pass

    def method2(self):
        print('real')

class Class2(Class1):
    def method(self): #抽象方法必須override
        super().method()
print('obj2')
# obj1 = Class1() #無法用抽象類別直接建立物件
obj2 = Class2()
obj2.method()

class Class3(Class2):
    pass #間接繼承抽象類別可以不用強制override抽象方法

#polymorphism(多型): 