# Write a program to calculate the sum of whole numbers.

num = int(input('Choose a number between 1 to 99 to see wha happens when we add them all from 1.'))

real_num= num+1
add = (real_num-1)*real_num
addition = add/2
print('The suumation of the all numbers is',addition)          


sum=0
for i in range(1,num+1):
    sum=sum+i
print(sum)
