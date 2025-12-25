# simply calculator
number1 = float(input("Enter your number 1 ;"))
number2 = float(input("Enter your number 2 ;"))
print( "Choose operation ; " )
print("1. add (+)")
print("2. subtract (-)")
print("3. Multiply (*)")
print("4.divide (/)")

choice = input(" Enter choice (1/2/3/4) ;")

if choice == "1" :
    print( " ruslet ; " , number1 + number2)

elif choice == "2" : 
    print("ruslet ; ", number1 - number2 )

elif choice == "3 " :
    print ("ruslet ; ", number1 * number2 )

elif choice == "4" :
    if number2 != 0 :
     print( "ruslet ; ", number1 / number2)

    else :
       print( "error : Divide by zero ")

else : 
   print( "invide choice ")

     



