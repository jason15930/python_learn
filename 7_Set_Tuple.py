set1 = {0, 1, 100, 3, 4, 55.0, 6.0, 8, 69, 7}
print(f'set1 = {set1}') #數值/布林元素的set結果會是固定的。但未必會依序排列
set2 = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0'}
print(f'set2 = {set2}') #字串元素的set每一次執行順序皆不同
#set 元素不可放入set, list, 等
#set2 = {[1, 2, 3], 0, 1, 2} 會出現TypeError: cannot use 'list' as a set element (unhashable type: 'list')
#set 元素若重複會自動消除
#set 無法取得元素
#set2[0] 會出現TypeError: 'set' object is not subscriptable

set2.add('a') #增加元素
print(f'set2.add(\'a\'), set2 = {set2}')
print(f'set2.difference({{\'a\', \'b\', \'c\', \'1\', \'2\', \'3\'}}) \
= {set2.difference({'a', 'b', 'c', '1', '2', '3'})}')
#顯示與()內set的差異(輸出內部set沒出現的元素)
set2.update(['b', 'c']) #將多個元素加入set，()內放list或set皆可(要的是元素)
print(f'set2.update([\'b\', \'c\']), set2 = {set2}')
print(f'set2.intersection([\'a\', \'b\', \'d\', \'e\']) \
= {set2.intersection(['a', 'b', 'd', 'e'])}') # 輸出兩set或list的交集

# print(dir(set))

