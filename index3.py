Roman=input("Enter a roman value to transform into decimal: ")
Roman_dictionary={ 'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}

total=0

for i in range(len(Roman)-1):
    if(Roman_dictionary[Roman[i]]>=Roman_dictionary[Roman[i+1]]):
        total+=Roman_dictionary[Roman[i]]
    else:
        total-=Roman_dictionary[Roman[i]]
total+=Roman_dictionary[Roman[-1]]
print("Decimal value ",total)