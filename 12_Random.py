import random

print(f'random.random() = {random.random()}') #回傳0~1的隨機浮點數
print(f'random.uniform(1, 3) = {random.uniform(1, 3)}') #回傳指定範圍內隨機浮點數
print(f'random.randint(1, 5) = {random.randint(1, 5)}') #回傳指定範圍內隨機整數
print(f'random.randrange(0, 100, 10) = {random.randrange(0, 100, 10)}') #回傳在指定間隔的指定範圍內隨機整數
list1 = ['a', 'b', 'c', 'd', 'e']
print(f'list1 = {list1}')
print(f'random.choice(list1) = {random.choice(list1)}') #回傳集合內隨機的一個元素
print(f'random.choice(list1, k=3) = {random.choices(list1, k=3)}') #回傳集合內隨機的k個元素，元素會重複，亂序
print(f'{random.choices(list1, weights=[1, 1, 1, 1, 10], k=14)}') 
#weight可以設定取出的比率(機率)，裡面數值的數量需與list內數量一致
#設置weight就可以不用在list中重複放同一個元素
print(f'random.sample(list1, 3) = {random.sample(list1, 3)}') #回傳集合內隨機的k個元素，元素不會重複，亂序
list1 = [1, 2, 3]
random.shuffle(list1) #回傳將list打亂後的新list
print(f'{list1}')

random.seed(10) #設定種子，下面的random每一次執行都是一樣的數
print(f'random.random() = {random.random()}')
print(f'random.randint(1, 5) = {random.randint(1, 5)}') #每一次執行都給固定的數
random.seed() #拿掉種子，或者()裡面放None
print(f'random.random() = {random.random()}')

print(f'random.gauss(50, 30) = {random.gauss(50, 30)}') #回傳用平均值與標準差推區間的隨機浮點數
print((f'random.getrandbits(4):b = {random.getrandbits(4):b}')) #回傳用指定位元數量組合而成的整數
