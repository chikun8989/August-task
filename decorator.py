import time 

def timer(func):
    def wrapper():
        start = time.time()
        
        func()
        
        end = time.time()
        
        print("Execuation time :",end - start)
    return wrapper
    

@timer
def test():
    for i in range(1000):
        pass
    
test()