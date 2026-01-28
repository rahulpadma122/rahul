def func():
    pass                    #To Bypass the function


def func1():                #declaring the function
    print("First Function")


func1()                     #calling function


#Sum of two numbers
def sum(num1, num2):        #parameters
    sum = num1 + num2
    print(sum)

sum(10,20)                  #arguments (actual values) 



def arbitaryArguments(*numbers):    #arbitary arguments (used when n no of arguments passed)
    for i in numbers:               #numbers act as an array when it is receives n no of inputs
        print(i)

arbitaryArguments(1,2,3,4)