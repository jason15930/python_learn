while True: #只要為True就會不斷循環
    print('123')
    break #break可中斷迴圈

i = 1
while i <= 3: #設條件控制迴圈
    print(f'{i} times')
    i+=1 #讓條件收斂(可以出現False)


i = 3
print('down count: ', end=' ')
while i: #用數值控制迴圈，只要數值不為0就會不斷循環，0才會中斷
    print(f'{i}', end=' ')
    i-=1
print()

list1 = ['a', 'b', 'c']
i=0
while i < len(list1): #用迴圈輸出list
    print(list1[i], end=' ')
    i += 1
print()

dict1={'one':1, 'two':2, 'three':3}
# list2=['one', 'two' ,'three']
list2 = list(dict1.keys()) #或者直接用list(dict1.values())，然後在while內輸出list[i]
i=0
while i < len(dict1): #用迴圈輸出dict
    print(dict1[list2[i]],end=' ')
    i+=1
print()

i = 10
while i:
    i-= 1
    if i == 7 or i == 4: continue #不執行下面敘述，繼續迴圈
    if i == 2: break #中斷迴圈
    print(f'{i}',end=' ')
print()

i = 10
while i:
    i -= 1
    if i == 5:
        break
    print(i, end=' ')
else: #若while迴圈順利執行完畢執行else敘述，途中遇到break而中斷就不會執行else敘述
    print('done', end='')
print()
