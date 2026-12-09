# 算數運算子
print(f"27 + 3 = {27 + 3}") #加
print(f"'str1' + 'str2' = {'str1' + 'str2'}") #字串相接
print(f"27 - 3 = {27 - 3}") #減
print(f"27 * 3 = {27 * 3}") #乘
print(f"'str1' * 3 = {'str1' * 3}") #字串重複
print(f"27 / 3 = {27 / 3}") #除
print(f"27 % 3 = {27 % 3}") #相除取餘數
print(f"27 ** 3 = {27 ** 3}") #次方
print(f"27 // 3 = {27 // 3}") #次方根
print()
# 比較運算子
print(f"27 == 3 : {27 == 3}") #等於
print(f"27 > 3 : {27 > 3}") #大於
print(f"27 < 3 : {27 < 3}") #小於
print(f"27 >= 3 : {27 >= 3}") #大於等於
print(f"27 <= 3 : {27 <= 3}") #小於等於
print(f"27 != 3 : {27 != 3}") #不等於
print()
# 邏輯運算子
print(f'True and false : {True and False}') #和
print(f'True or false : {True or False}') #或
print(f'not True: {not True}') #非(反向)
# python的邏輯運算子不用&&、||、!，而是用英文單字
print()
# 位元運算子
    #n進位表示
print(f"0b1010 = {0b1010}") #二進位
print(f"0o12 = {0o12}") #八進位
print(f"0xa = {0xa}") #十六進位
    #任何進位轉指定進位
print(f"bin(123) = {bin(10)}") #轉二進位
print(f"oct(123) = {oct(10)}") #轉八進位
print(f"hex(123) = {hex(10)}") #轉十六進位
    #格式化輸出n進位
print(f"10:b = {10:b}") #格式化顯示二進位
print(f"10:o = {10:o}") #格式化顯示八進位
print(f"10:x = {10:x}") #格式化顯示十六進位
    #運算子
print(f"bin(0b11001001 << 1) = {bin(0b11001001 << 1)}") #位元右移
print(f"bin(0b11001001 >> 1) = {bin(0b11001001 >> 1)}") #位元左移
print(f"bin(0b11001001 & 0b11111111) = {bin(0b11001001 & 0b11111111)}") #位元和
print(f"bin(0b11001001 | 0b11111111) = {bin(0b11001001 | 0b11111111)}") #位元或
print(f"bin(~0b11001001) = {bin(~0b11001001)}") #位元非(反向)
#python數值型態沒有記憶體位元，沒有首位符號表示正負的概念，因此右移只有補0的一種
#python沒有條件運算子?:

print(f'{{1 is 1}} = {1 is 1}') #判斷物件相等
print(f'{{[1] is [1]}} = {[1] is [1]}')
print(f'{{1 in [1, 2]}} = {1 in [1, 2]}') #判斷某個元素是否存在於指定的資料中
print(f'{{\'hi\' in \'hight\'}} = {'hi' in 'hight'}')