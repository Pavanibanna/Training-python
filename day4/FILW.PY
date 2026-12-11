def hello():
    try :
        return "hello"
    finally:
        return "bye"
print(hello())