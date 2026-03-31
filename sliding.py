Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sliding
a="data science"
>>> a[::]
'data science'
>>> a[::1]
'data science'
>>> a[::2]
'dt cec'
>>> #ex
>>> a="cloud computing"
>>> a[::4]
'cdmi'
>>> a[::2]
'codcmuig'
>>> a[::6]
'cci'
>>> a[5:]
' computing'
>>> a[3:11]
'ud compu'
>>> a[:9]
'cloud com'
>>> a="machine learning"
>>> a[2:10:2]
'ciel'
>>> a[0:15:4]
'miln'
>>> a="python course"
>>> a[-1:-9:2]
''
>>> a[-1:-9:-2]
'ero '
>>> a[-3:-13:-3]
'rcoy'
>>> #rules
>>> a[7:3:2]
''
>>> a[-6:-5:-2]
''
>>> a[::-1]
'esruoc nohtyp'
