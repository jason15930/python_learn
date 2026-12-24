for i in range(0, 10): # 0 <= i < 10，range範圍
    print(i, end='\t')
print()

for i in range(0, 10, 2): #0~9，遞增為2(一次兩步)
    print(i, end='\t')
print()

for i in reversed(range(0, 10)): #倒數
    print(i, end='\t')
print()

for i in 'abcdefghijklmnopqrstuvwxyz': #走訪物件(字串)，變數會取得物件的元素
    print(i, end='')
print()

for i in ['one', 'two', 'three']: #走訪list
    print(i, end='\t')
print()

for i in {'1', '2', '3', '1'}: #走訪set
    print(i, end='\t')
print()

for i in ('1', 2, True): #走訪tuple
    print(i, end='\t')
print()

for i in {'one':1, 'two':2, 'three':3}: #走訪dict(i會取得dict的key，需要values可以用.values()方法)
    print(i, end='\t')
print()

#用for給list設值
list1 = [x**2 for x in range(1, 5)] #[運算式 for 變數 in 範圍/集合物件]
print(f'lsit1 = [x**2 for x in range(1, 5)], list1 = {list1}')

list1 = [x for x in [-1, 2, -3, 4] if x>0] #[運算式 for 變數 in 範圍/集合物件 if 條件]
print(f'list1 = [x for x in [-1, 2, -3, 4] if x>0], list1 = {list1}')


#兩個變數，變數取得相對應的索引資料，資料須符合兩個元素，讓變數能夠對應
for i, j in 'aA', 'bB', 'cC', 'dD': #字串只能2個字元，一個變數取一個索引
    print(i, j, sep='/', end='\t')
print()

for i, j in ('aA', 'bB'),('cC', 'dD'): #用集合的方式控制資料
    print(i, j, sep='/', end='\t')
print()

for i, j in {'one':1, 'two':2, 'three':3}.items(): #dict.items()回傳的是(key:value)的集合
    print(i,j,sep=':', end='\t')
print()

list1 = ['a', 'b', 'c']
print(f'list(enumerate(list1)) = {list(enumerate(list1))}')
#enumerate會幫list把索引與對應值做集合
for i, j in enumerate(list1):
    print(i, j, sep='/', end='\t')
print()

#zip():將不同集合中相同索引的元素組合起來。若有集合元素超過另一個的長度，多出來的會忽略
list2 = ['A', 'B', 'C', 'D']
print(f'list1 = {list1}, list2 = {list2}')
print(f'list(zip(list1, list2)) = {list(zip(list1, list2))}') #zip-list
print(f'list(zip(\'abcd\', \'ABCD\')) = {list(zip('abcd', 'ABCD'))}') #zip-str
print(f'{list(zip(range(0, 5), range(5, 15)))}') #zip-range

for i, j in zip(range(0, 5), range(5, 15)): #用zip做兩個變數的in range
    print(i, j, sep='/', end='\t')
print()

for i, j in zip('abcd', 'ABCD'):  #用zip做兩個變數的in str
    print(i, j, sep='/', end='\t')
print()

for i, j in zip(list1, list2): #用zip做兩個變數的in list
    print(i, j, sep='/', end='\t')
print()