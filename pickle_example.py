# # #1
# import pickle
# student_info=[1,2,3,4,5]
# print(type(student_info))
# # pickling the data
# pickle_data=pickle.dumps(student_info)
# print(pickle_data)
# print(type(pickle_data))
# print()
# # unpickling the data
# unpickle_data=pickle.loads(pickle_data)
# print(type(unpickle_data))
# print(unpickle_data)




# #2
# import pickle

# # Python object
# data = {"name": "Alice", "age": 25}

# # Serialize (save to file)
# with open("data.pkl", "wb") as f:
#     pickle.dump(data, f)

# # Deserialize (load from file)
# with open("data.pkl", "rb") as f:
#     loaded_data = pickle.load(f)

# print(loaded_data)