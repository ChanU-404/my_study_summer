f = open("C:/Users/User/Desktop/2025/여름방학/코딩공부/doit/새파일.txt", 'w')
for i in range(1,11):
    data = "%d번째 줄입니다.\n" %i
    f.write(data)
f.close()