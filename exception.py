try :
    a=int(input("n : "))
    b=int(input("n: "))
    c=a/b
except:
    print("some error occured")
else:
    print(c)
finally:
    print("finished")

