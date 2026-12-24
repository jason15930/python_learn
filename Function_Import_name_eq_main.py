#在import此檔案會直接執行檔案中的程式
print(f'You import this file: __name__ =  {__name__}')
#用 if __name__ == '__main__': 讓其他程式import此檔案時不會執行到此檔案的行為
if __name__ == '__main__':
    print('you cant\' see this message')