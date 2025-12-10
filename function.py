# finding perfect number 

def perfect_number(number):
    s = 0  
    
    for i in range(1, number):
        if number % i == 0:
            s += i
    
    
    if s == number:
        return True
    else:
        return False

a= int(input("Enter a number"))

print(perfect_number(a))




                
            
                





