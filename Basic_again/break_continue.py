#break used to terminate the loop when encountered
#continue terminated in the current iteration & continues execution of the loop 
#with the next iteration. 

# i=1
# while i<=5:
#     print(i)
#     if(i==3):
#         break
#     i+=1
# print("end of loop")

i=1
while i<=10:
    if(i%2 !=0):
        i+=1
        continue #skip
    print(i)
    i += 1