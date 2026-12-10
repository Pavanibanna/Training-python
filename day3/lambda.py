def fz(a):
    return a.split(':')
fz('root:x:bin:bash')
print(fz('root:x:bin:bash'))
#change above code into lambda function
fz = lambda a: a.split(':')
print(fz('root:x:bin:bash'))