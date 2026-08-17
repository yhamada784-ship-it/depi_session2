def factorial(num:int)-> int :
    '''
    calculate n! using recursion 
    Args:
         num(int):user input the int number
    return :
           num int : return the factorial

    '''
    if num==0 :
        return 1
    return num * factorial(num -1)


def is_prime(num:int)->bool :
    '''
    cheek for the number is prime or not 

    Args:
        num(int):number for cheek
    returns:
           bool:true if number is prime or false if number is not prime 

    '''
    if num < 2 :
        return False
    for i in range(2,num):
        if num % i==0:
            return False
    return True


def common_divisor(num1:int,num2:int)->list[int]:
    '''
    this function  help to common divisor 
    args:
         num1:int 
         num2:int
    returns : list 


    
    '''
    lista1=[]
    for i in range(1,num1+1):

        if num1%i==0 and num2%i==0  :
            lista1.append(i)
    
        
    return lista1
        

            

