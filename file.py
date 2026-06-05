read_handle = open("new.txt", "r")
write_handle = open("output.txt","w")

for line in read_handle:
    num = int(line)
    
    write_handle.write(f"Table for {num}:\n")

    for second_number in range(1,11):
        write_handle.write(f"{num} x {second_number} = {num * second_number}\n")

    write_handle.write(f"{"-" * 25}\n")
print("Printed !")

read_handle.close()
write_handle.close()