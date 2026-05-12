# #qs1
# cities=["ctg","dhaka","rajshahi","bogura","khulna"]
# heroes=["thor","ironman","captain","shakiman"]
# print(heroes[0],end=" ")
# print(heroes[1],end=" ")
# def print_len(list):
#     print(len(list))


# def print_list(list):
#     for item in list:
#         print(item,end=" ")
# print_list(heroes)  

# print_len(cities)
# print_len(heroes)

# def cal_fact(n):
#     fact=1
#     for i in range (1,n+1):
#         fact *=i
#     print(fact)
# cal_fact(6)


def converter(usd_val):
    bd_val = usd_val*181
    print(usd_val,"USD =",bd_val,"BD")

converter(25)