
data=[4,45,10,9,3,40]
largest=0
Secondlargest=0
for i in data:
    if largest<i:
        Secondlargest=largest
        largest=i

    elif Secondlargest<i:
        Secondlargest=i

print("The second largest value is:",Secondlargest)