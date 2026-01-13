"""
Date-1 Task(13-01-2026)
Here i wil start with the basic concept in python for ds 
1.for
2.while
3.break
4.continure

#second section
1.indexing 
2.sclicing
3.reverse
4.start
"""
# for loop 
list=[20,30,49,59]
for i in list:
    print(i)

# also use for loop to interate the multiple part 
# its help to interate the parrallel iteration in use dictionaries 
points=[(1,3),(4,5),(7,8)]
for x,y in points:
    print(f"{x=} and {y=}")

# some times loop will headers empty but header executes ones nothing execute body 
for emp in []:
    print(emp)    

# like next part dep dive into loop  list range string
for index in range(5):
    print(index)    


# loop using in dictory 
dict={
    "name":"manish",
    "dept":"cse",
    "branch":"be",
    "regno":3502210558
}    

#for x in dict:
    #print(x)
#for x in dict.keys():
    #print(x) 
for x in dict.values():
    print(x)   

for x,y in dict.items():
     print(x, "->", y)   


input=[2,3,4,5,6,7,8,9]
target=5
for  num in input:
    print(f"processing..{num}")
    if target==9:
        print(target) 
        break    

# iterating the index of the loop 
x1=["manish","lorast","latest","subtoruday"]    
for x in range(len(x1)):
    f=x1[x]
    print(f,x)

#he enumerate()function takes an iterable as an argument and generates tuples of the form (index, item).
for i,j in enumerate(x1):
    print(i,j)   

for _ in range(3):
         print("helle knowck")  