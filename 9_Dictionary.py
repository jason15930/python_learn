dict1 = {'one':1, 'two':2, 'three':3, True:[1, 2, 3], 100:{'a', 'b', 'c'}}
#dict的鍵不能重複，值可以重複
#dict的鍵可以是任意基本型態,不可為list、set等
#dict的值可以是任意型態，可為list、set等
print(f'dict1 = {dict1}') #直接輸出dict
dict2 = {'one':1,
         'two':2,
         'three':3} #鍵:值,可以分行寫
print(f'dict2 = {dict2}')
print(f'dict1[\"three\"] = {dict1["three"]}') #取值，dict無法用索引值取元素，只能用對應鍵
print(f'dict1[True] = {dict1[True]}')

dict1['new'] = 'new value' #新增一個元素
print(f'dict1[\'new\'] = \'new value\', dict1 = {dict1}')

dict1.update({'new1':1, 'new2':2}) #新增多個鍵:值，串接dict
print(f'dict1.update({{\'new1\':1, \'new2\':2}}), dict1 = {dict1}')

del dict1['new'] #刪除一個元素, 如果沒有對應的key會報錯
print(f'del dict1[\'new\'], dict1 = {dict1}')

print(f'dict1.get(True) = {dict1.get(True)}') #取得dict元素的值，與dict[key]同，如果沒有對應的key會回傳None
dict1.pop(100) #刪除一個元素，同del dict1[key]，如果沒有對應的key會報錯
print(f'dict1.pop(100), dict1 = {dict1}')
dict1.popitem() #刪除最後一個元素
print(f'{dict1}')
print(f'dict1.keys() = {dict1.keys()}') #回傳dict所有的key
print(f'dict1.values() = {dict1.values()}') #回傳dict所有的元素值
print(f'dict1.items() = {dict1.items()}') #回傳所有元素的鍵與值，以(鍵, 值)表示

# dict1.clear() #清除所有元素

# print(f'dir(dict) = {dir(dict)}')

#用dic寫switch-case
dict2 = {1:'one', 2:'two', 3:'three'}
if 1 in dict2: #if key in dict
    print(f'1 is in dict2, value: {dict2[1]}')

def mach_name(dict2): #寫函式
    match dict2:
        case 1:
            print(f'mach 1')
        case 2 | 3: #在case裡面不是用邏輯運算子or，而是對比的|
            print(f'mach 2 or 3')
        case _:
            print(f'no mach')

mach_name(2)