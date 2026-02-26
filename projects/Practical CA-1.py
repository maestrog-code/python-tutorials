#Question 1
name= 'Cuthbert'
age= 20
marks= [90,80,70,60,50]

print("My name is", name)
print("I am", age, "years old")
print("I scored", marks, "marks")

#Question 2
mark=int(input("Enter your marks: "))
if mark>=90:
    print("Grade A")
elif mark>=75:
    print("Grade B")
elif mark>=60:
    print("Grade C")
else :
    print("Grade F")

#Question 3
numbers=[1,2,3,4,5]
for number in numbers:
    print(number)

print('First element:', numbers[0])
print('Last element:', numbers[-1])
print('Length of list:', len(numbers))
    