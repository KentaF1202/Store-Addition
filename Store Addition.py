#Store Addition

#The purpose of this program is to generate some random items
#at a store and for the user to find the total cost of those
#items including tax

import random
import time

def randPrice():
    return (random.randint(1, 100) - 0.01)

def rand5Price():
    return ((random.randint(5,100)//5)*5 - 0.01)

def roundTo2(x):
    return '{:.{prec}f}'.format(float(x), prec=2)

def main():
    while (True):
        startTime = time.clock()
        #x = randPrice()
        #y = randPrice()
        #z = randPrice()
        x = rand5Price()
        y = rand5Price()
        z = rand5Price()
        total = (x + y + z) * 1.07
        print(x, y, z)
        userTotal = input()
        print("Took ", (roundTo2(time.clock() - startTime)), " seconds")
        print("Correct\n") if (roundTo2(userTotal) == roundTo2(total)) else print('{:.{prec}f}'.format(total, prec=2), "\n")
main()
