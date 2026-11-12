#Name: Echo Post
#Class: 5th Hour
#Assignment: HW16

import random

#1. import the "random" library

#2. print "Hello World!"
print("Hello World")
#3. Create three variables named a, b, and c, and allow the user to input an integer for each.
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
c = int(input("Enter another number: "))
#4. Add a and b together, then divide the sum by c. Print the result.
sum_of_a_b = a + b
divide = sum_of_a_b / c
print(divide)
#5. Round the result from #3 up or down, and then determine if it is even or odd.
print(round(divide))
if divide % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")
#6. Create a list of five different random integers between 1 and 10.
int_list = [random.randint(1,10), random.randint(1,10), random.randint(1,10), random.randint(1,10), random.randint(1,10)]
print(int_list)
#7. Print the 4th number in the list.
print(int_list[3])
#8. Append another integer to the end of the list, also random from 1 to 10.
int_list.append(random.randint(1,10))
print(int_list)
#9. Sort the list from lowest to highest and then print the 4th number in the list again.
int_list.sort()
print(int_list[3])
#10. Create a while loop that starts at 1, prints i and then adds i to itself until it is greater than 100.
i = 1
while i <= 100:
    print(i)
    i += i
#11. Create a list containing the names of five other students in the classroom.
five_names = ["Neely", "Cruz", "Lila", "Santi", "Anthony"]
#12. Create a for loop that individually prints out the names of each student in the list.
for name in five_names:
    print(name)
#13. Create a for loop that counts from 1 to 100, but ends early if the number is a multiple of 10.
for e in range(1, 100):
    if e % 10 == 0:
        break
    else:
        print(e)
#14. Free space. Do something creative. :)
for echo in range(1, 100 + 1):
    if echo % 5 == 0:
        print("echo", echo)
    else:
        print("not echo")