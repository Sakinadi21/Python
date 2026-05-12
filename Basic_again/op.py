# f=open("demo.txt","r")
# # data = f.read()#(5) 5letter only
# # print(data)
# # print(type(data))
# # f.close()

# line1=f.readline()
# print(line1)
# f.close()

# # data=f.read()  #reads entire file
# # data=f.readline() #reads one line at a time

# f=open("demo.txt","a")
# f.write("When will we be together?")
# f.close()

with open("demo.txt","r") as f:
    data =f.read()
    print(data)

with open("demo.txt","w")as f:
    f.write("new data")