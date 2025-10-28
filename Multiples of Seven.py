###Multiples of 7
import random

def main():  
    while (True):
        x = random.randint(0,30)
        print("7 times ", x)
        y = input()
        if (x*7 != int(y)):
            print("wrong")
            print(x*7)

main()
        
