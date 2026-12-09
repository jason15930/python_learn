list1 = ['str', 10, 1.1, True, ['a', 'b']]
print(f'list1 = {list1}')
print(f'list1[1] = {list1[1]}') #index取元素
print(f'list1[4] = {list1[4]}')
print(f'list1[4][1] = {list1[4][1]}') #list內list的元素
list1[2] = 3.3 #修改元素
print(f'list1[2] = 3.3, list1 = {list1}')
list2 = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f'list2 = {list2}')
print(f'list2[3:8] = {list2[3:8]}') #切片
print(f'list2[3:8:2] = {list2[3:8:2]}') #設階
print(f'list2[2:][5] = {list2[2:][5]}') #切片結合index
print(f'list2[2:][0:5] = {list2[2:][0:5]}') #切片結合切片
#可以把切片結果當作一個list

list2.append(['a', 'b', 'c']) #新增單個元素
print(f'list2.append([\'a\', \'b\', \'c\']), list2 = {list2}')

list2 += ['d', 'e', 'f'] #新增多個元素(將list串接)
print(f'list2 += [\'d\', \'e\', \'f\'], list2 = {list2}')

del list2[10:] #移除元素(配合取元素或切片)
print(f'del list2[10:], list2 = {list2}')

print(f'dir(list)= {dir(list)}') #可以取得list能使用的方法，也可以放變數進dir()
# print(help(list)) #可以取得list能使用的方法和其說明，也可以放變數進help()
#'__xx__':特殊方法，ex:__add__: list1 + list2 , __getitem__: list[n]
#'xx':一般方法，ex:list.append(''), list.count()
list3 = list2[:8] #切片複製list，不會影響原list
print(f'list3 = list2[:8].copy(), list3 = {list3}')
list4 = list3 #指向list，會影響原list
list4.append(0)
print(f'list4 = list3, list4.append(0), list3 = {list3}, list4 = {list4}')
list3 = list2.copy() #複製list，不會影響原list
print(f'list3 = list2.copy(), list3 = {list3}')

print(f'len(list3) = {len(list3)}') #顯示list長度
print(f'max(list3) = {max(list3)}') #顯示list元素最大值，只有list內元素型態相同時才可以比較
list3.insert(5, 'str') #指定位置新增元素
print(f'list3.insert(5, \'str\'), list3 = {list3}')
print(f'list3.index(\'str\') = {list3.index('str')}') #顯示指定元素的位置，若元素不存在會報錯
print(f'\'str\' in list3 = {'str' in list3}') #顯示指定元素是否存在於list
print(f'list3.count(\'str\') = {list3.count('str')}') #數指定元素出現的次數，元素不存在就是0次
list3.pop(5) #移除指定位置元素(沒有指定位置，預設為最後一個元素)，同del list3[5]
print(f'list3.pop(5), list3 = {list3}')
list3.remove(0) #移除指定元素
print(f'list3.remove(0), list3 = {list3}')
list3.reverse() #list元素反轉
print(f'list3.reverse(), list3 = {list3}')
list3.sort() #依序排列list元素
print(f'list3.sort(), list3 = {list3}')
list3.extend(['a', 'b']) #從最後一位新增多個元素，同list3 += ['a', 'b']
print(f'list3.extend([\'a\', \'b\']), list3 = {list3}')
list3.clear() #清除list內所有元素，不會刪除變數
print(f'list3.clear(), list3 = {list3}')