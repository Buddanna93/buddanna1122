try:
    a=int(input("n: "))
    b=int(input("n: "))
    c=a/b
except:
    print("error occurs")
else:
    print(c)
finally:
    print("finished")
