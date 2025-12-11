a=[1,2,3,4,100,6,7,8,9]

result={}
for i in range(1,len(a)+1):
    count=0
 
    for j in a:
        if j % i ==0:
            count=count +1
    result[i]=count

print(result)
