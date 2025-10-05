

def aggregate(matrix):
    summa = 0
    for x in matrix:
        for y in x: 
            summa +=y
    return summa
             
massive = ([5,6,7],[5,6,7])
print(aggregate(massive))
print (type(massive))



""" 
def counter(arg1):
    res=arg1+1
    print(res)

var = 10

counter(var)


def counter(arg1):
    res=arg1+1
    return res

print(counter(var))





 """
