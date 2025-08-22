f = open("C:/Users/User/Desktop/2025/여름방학/코딩공부/doit/새파일.txt", 'r')
while True :
    line = f.readline()
    if not line : break
    print(line)
f.close()