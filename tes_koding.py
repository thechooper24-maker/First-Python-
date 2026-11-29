#Korelasi sederhana x=[1,2,3,4], y=[2,4,5,8]


import math

def Korelasi_Sederhana(X,y) :
    n = len(x)
    rata_x = sum(x)/n
    rata_y = sum(y)/n

    sxy = sum ((a - rata_x) * (b - rata_y) for a,b in zip(x,y))
    sxx = sum ((a - rata_x) ** 2 for a in x)
    syy = sum ((b - rata_y) ** 2 for b in y)
    return sxy / math.sqrt(sxx * syy)

x = [1,2,3,4]
y = [2,4,5,8]

r = Korelasi_Sederhana (x,y)

print("Korelasi (r) =", r)
