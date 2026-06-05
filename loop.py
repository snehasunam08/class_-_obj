#3 types: FOR, WHILE, NESTED
# JUMP Statements - BREAK , CONTINUE, PASS(empty statement) work inside for and while loop
#These work inside both for and while loops:
# break → stops the loop
# continue → skips to next iteration
# pass → does nothing (placeholder) 


#BREAK, CONTINUE AND PASS work inside both for and while loops.
for i in range(5):
    print(i)

i = 0

print(i)
i = i + 1
#for = runs fixed number of times 
#while = runs until the condition becomes false.

#using CONTINUE print all the numbers till 10

i = 1
while i <= 10:
     continue 
     i = i + 1
    
     print(i)
   

#same using for loop

number = [1,2,3,4,5,6,7,8,9]
for i in number:
    if i % 2 == 0:
        continue
    print(i)
read_handle = open("input.txt", "r")
write_handle = open("output.txt","w")

for line in read_handle:
    num = int(line)
    
    write_handle.write(f"Table for {num}:\n")

    for second_number in range(1,11):
        print(f"{num} * {second_number} = {num * second_number}\n")

    write_handle.write("" * 25)

read_handle.close()
write_handle.close()