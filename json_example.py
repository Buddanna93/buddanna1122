# #loads

# import json
# data='{"one":10,"two":20,"three":30,"four":40}'
# print(type(data))
# new_data=json.loads(data)
# print(type(new_data))

# #dumps

# import json
# data={"one":1,"two":2,"three":3}
# print(type(data))
# new_data=json.dumps(data)
# print(type(new_data))

# #load 

# import json
# try:
#     with open("into.json","r")as fh:
#         if fh.readable():
#             new_data=json.load(fh)
#             for i,j in new_data.items():
#                 print(i,"->",j)
# except Exception as e:
#     print(e)


# # #DUMP

# import json
# stu_info={
#     "name":"budda",
#     "age":22,
#     "degree":"Be",
#     "stream":"cs",
#     "marks":99,
#     "skills":["python","java","sql"],
#     "address":"bengalore"
# }
# try:
#     with open("student.json","w")as fh:
#         if fh.writable():
#             json.dump(stu_info,fh)
#             print("data is dumped")
# except Exception as e:
#     print(e)    