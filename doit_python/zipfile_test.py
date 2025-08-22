import zipfile

with zipfile.ZipFile('mytext.zip', 'w', compression = zipfile.ZIP_LZMA, compresslevel=9) as myzip :
    myzip.write('a.txt')
    myzip.write('b.txt')
    myzip.write('c.txt')

with zipfile.ZipFile('mytext.zip') as myzip:
    myzip.extractall()
