#program for performing division of two numbers
#Div2.py
try:
    print("Program execution started")
    s1=input("Enter first value:") 
    s2=input("Enter second value:")
    #convert str type value into int type
    a=int(s1)#------------------------Exception generated stmt---ValueError
    b=int(s2)#------------------------Exception generated stmt----ValueError
    print("First value:",a)
    print("Second value:",b)
    c=a/b#-------------------------------Exception generated stmt----ZeroDivisionError
    print("Div=",c)
    print("Program execution ended")
except ZeroDivisionError: 
    print("Chutiya ho kya 0 se divide kabhi kuch huaa hai ...haan ..baklol")
except ValueError:
    print("wrong symbol,alpha etc..plx enter right value")
else:
    print("-----else block----")
    print("First value:",a)
    print("Second value:",b) 
    print("Div=",c)
    print("Program execution ended")
finally:
    print("------finally block--")
    print("Program execution ended")
