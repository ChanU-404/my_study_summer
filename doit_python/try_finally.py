try : 
    f = open('foo.txt', 'w')
    print(f.read())
finally : 
    f.close()


