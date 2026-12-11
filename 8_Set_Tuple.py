set1 = {0, 1, 100, 3, 4, 55.0, 6.0, 8, 69, 7}
print(f'set1 = {set1}') #數值/布林元素的set結果會是固定的。但未必會依序排列
set2 = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0'}
print(f'set2 = {set2}') #字串元素的set每一次執行順序皆不同
#set 元素不可放入set, list, 等
#set2 = {[1, 2, 3], 0, 1, 2} 會出現TypeError: cannot use 'list' as a set element (unhashable type: 'list')
#set 元素若重複會自動消除
#set 無法取得元素
#set2[0] 會出現TypeError: 'set' object is not subscriptable

print(f'\'0\' in set2{'0' in set2}') #顯示指定元素是否存在於set
set2.add('a') #增加元素
print(f'set2.add(\'a\'), set2 = {set2}')
print(f'set2.difference({{\'a\', \'b\', \'c\', \'1\', \'2\', \'3\'}}) \
= {set2.difference({'a', 'b', 'c', '1', '2', '3'})}')
#顯示與()內set的差異(輸出內部set沒出現的元素)
set2.update(['b', 'c']) #將多個元素加入set，()內放list或set皆可(要的是元素)
print(f'set2.update([\'b\', \'c\']), set2 = {set2}')
print(f'set2.intersection([\'a\', \'b\', \'d\', \'e\']) \
= {set2.intersection(['a', 'b', 'd', 'e'])}') # 輸出兩set或list的交集(都有出現的元素)
print(f'set2.union([\'a\', \'b\', \'c\', \'d\', \'e\']) \
= {set2.union(['a', 'b', 'c', 'd', 'e'])}') # 輸出兩set或list的聯集(兩set所有元素，有重複只輸出一次)
set2.discard('x') #刪除一個指定元素，若指定元素不存在不會做任何動作
print(f'set2.discard(\'x\'), set2 = {set2}')
set2.remove('a') #刪除一個指定元素，若指定元素不存在會報錯
print(f'set2.remove(\'a\'), set2 = {set2}')
set2.pop() #任意刪除一個元素
print(f'set2.pop(), set2 = {set2}')
# print(dir(set))
print()


tuple1 = ('1', 1, {1, 2, 3}, [1, 2, 3])
print(f'tuple1 = {tuple1}')
tuple2 = (0, 1, 2, 3, 4, 5, 5, 5, 5)
print(f'tuple2 = {tuple2}')
print(f'tuple2[:5] = {tuple2[:5]}') #取得元素
tuple2 += (6, 7, 8) #增加元素(只有此方法增加，無append或insert)
print(f'tuple2 += (6, 7, 8), tuple2 = {tuple2}')
print(dir(tuple))
