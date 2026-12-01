#! /usr/bin/env Python3
import random
iskomoe = random.randint(1,100) # Задуманное число
k=6 # Количество попыток    

def sravnenie(a,b,j): # Где a - введенное число, b - задуманное число, j - количество попыток
    if a > b: 
        print (f"Попытка № {j}:" + "Вы не угадали," + f" число {a} боольше задуманного")
       
    elif a < b:
        print (f"Попытка № {j}:" + f"Вы не угадали, число {a} меньше задуманного ")
    else:
        print (f"Попытка № {j}:" + "Вы угадали с " + f"{j} попытки" + "Задуманное число было " + f"{b}")    

for i in range (1,k):
 if i == k -1 : 
    print("Вы исспользовали все попытки. Игра окончена." + f" Искомое число былло {iskomoe}")
    break
 print ("Введите число от 1 до 100") 

 vvedennoe= int (input())

 sravnenie (vvedennoe, iskomoe, i)


   
    
