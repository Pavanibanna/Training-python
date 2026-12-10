l=[]
for var in [1,2,3,4,5]:
    if (var>3):
        r=var+100
        l.append(r)
    else:
        r=var+50
        l.append(r)
print(l)

#list comprehension equivalent
l2 = [var+100 if var>3 else var+50 for var in [1,2,3,4,5]]
print(l2)