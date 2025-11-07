L = [1,2,3,4,5]
print(L)
def nombre(L):
    nb1 = L[0]
    nb2 = L[-1]
    L[-1] = nb1
    L[0] = nb2 
    print(L)
nombre(L)