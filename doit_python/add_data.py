f = open("C:/Users/User/Desktop/2025/여름방학/코딩공부/doit/새파일.txt",'a')
for i in range(11,20):
    data = "%d번째 줄입니다.\n" %i
    f.write(data)
f.close()
