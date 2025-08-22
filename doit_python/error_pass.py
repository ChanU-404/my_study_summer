try : 
    f = open("나 없는 파일", 'r')
except FileNotFoundError :
    pass