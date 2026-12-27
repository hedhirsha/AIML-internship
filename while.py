n =5
i = 1
count =  1
while i<=5:
    count= count *i
    i+=1

print(count)

n = 5
i =0 
a=0
b=1
while i<5:
    print(a,end = "")
    c = a+b
    a = b
    b = c
    i+= 1

n1 = 153
temp = n1
count = 0
total = 0
while temp > 0:
    count +=1
    temp//= 10

temp = n1
while temp > 0:
    digit = temp%10
    total +=digit**count
    temp//=10

if total == n1:
    print("\n it is a armstrong number")
    

n2 = 3
i = 1
count = 0
while i <= n2:
    if n2%i ==0:
        count += 1
    i+=1
if count ==2:
    print("It is a prime number")
else:
    print("It is not a prime number")

n3 = 10
num = 1
while num<= n3:
    i = 1
    count = 0

    while i <= num:
        if num%i ==0:
            count+=1
        i+=1
    if count ==2:
        print(num)
    num+=1

n4 = 15
n5 = 30
i =1 
while i<=n4 and i<= n5:
    if n4%i == 0 and n5%i == 0:
        gcd = i
    i+=1

print(gcd)

while True:
    if i%n4 ==0 and i%n5 == 0:
        print(i)
        break
    i+=1

n6 = 10
binary =""
while n6 > 0:
    rem = n6%2
    binary = str(rem)+binary
    n6//=2
print(binary)

n7 = 1010
decimal = 0
i = 0
while n7>0:
    digit = n7%10
    decimal += digit *(2**i)
    n7 //= 10
    i+=1
print(decimal)

n8 = 1223344
temp = n8
seen =[]
while temp>0:
    digit = temp %10
    if digit not in seen:
        count =0
        temp1 = n8
        while temp1 >0:
            rem = temp1%10
            if rem ==digit:
                count+=1
            temp1//=10

        print(digit,count)
        seen.append(digit)
    temp//=10

n9 = 12004002
with_out_zero = ""
while n9>0:
    digit = n9%10
    if digit !=0:
        with_out_zero= str(digit) +with_out_zero
    n9//=10
print(with_out_zero)

n10 = 3456
odd = 0
even = 0 
while n10>0:
    digit = n10%10
    if digit%2==0:
        even+=1
    else:
        odd+=1
    n10//=10
print("even :",even,"odd:",odd)

n11 = 123456
largest = -1
second = -1
while n11>0:
    digit = n11%10
    
    if digit>largest:
        second = largest
        largest = digit
    elif digit>second and digit!= largest:
        second = digit
    n11//=10
print(second)

a = 3
b=3
result = 1
i= 1
while i<=b:
    result *=a
    i+=1
print(result)


total = 0
while True:
    num =int(input("enter number"))

    if num ==0:
        break
    total += num

print(total)


pattern questions using while loop

n12= 5
i = 1
while i<=n12:
    j = 1
    while j<=i:
        print("*",end= "")
        j+=1
    print()
    i+=1

i = 5
while i>=1:
    j=1
    while j<=i:
        print("*",end ="")
        j+=1

    print()
    i-=1


n12= 5
i = 1
while i<=n12:
    j = 1
    while j<=i:
        print(j,end= "")
        j+=1
    print()
    i+=1


i = 5
while i>=1:
    j=1
    while j<=i:
        print(j,end ="")
        j+=1

    print()
    i-=1 

n13 = 5
i = 1
while  i<= 5:
    j=1
    while j<= i:
        print(i,end="")
        j+=1

    print()
    i+=1


i = 1
num = 1
while i <= 5:
    j=1
    while j <= i:
        print(num,end=" ")
        num+= 1
        j+=1
    print()
    i+=1

i =1 
while i <= 5:
    j = 1
    while j<= 5:
        print("*",end="")
        j+=1
    print()
    i+=1

i = 1
while i<=5:
    j=1
    while j<= i:
        print(chr(64+j),end = "")
        j+=1
    print()
    i+=1

i = 5
while i>=1:
    j=1
    while j<=i:
        print(chr(64+j),end ="")
        j+=1

    print()
    i-=1 


i = 1
while i<=5:
    j=1
    while j<= 5-i:
        print(" ",end = "")
        j+=1

    k = 1
    while k<= 2*i-1:
        print("*",end = "")
        k+=1


    print()
    i+=1

i = 5
while i>=1:
    j=1
    while j<= 5-i:
        print(" ",end = "")
        j+=1

    k = 1
    while k<= 2*i-1:
        print("*",end = "")
        k+=1


    print()
    i-=1

i = 5
while i>=1:
    j=5
    while j>=i:
        print(j,end ="")
        j-=1

    print()
    i-=1

n13 = 5
i = 1
while  i<= 5:
    j=1
    while j<= i:
        print(i,end=" ")
        j+=1

    print()
    i+=1

n = 5
i = 1
while i<=n:
    j = 1
    while j<= n:
        if i==1 or i==n or j==1 or j==n:
            print("*",end= "")
        else:
            print(" ",end = "")
        j+=1
    print()
    i+=1

i = 1

while i <= 5:
    j = 1

    while j<= 5-i:
        print(" ",end = "")
        j+=1
    j=1
    while j <= i:
        print(j, end="")
        j += 1

    j = i - 1

    while j >= 1:
        print(j, end="")
        j -= 1

    print()
    i += 1













    


     

    