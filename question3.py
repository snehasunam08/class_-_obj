#Ask the user for their mark and perform the following validations:
     # >mark has to be positive 
     # > mark has to be less than 100
     # >pass mark = 32
     # print "passed" if the user passes or else,print the appropriate message(mark has to be less than 100)

mark = int(input("Enter your mark: "))

if mark < 0:
    print("Mark has to be positive")

elif mark > 100:
    print("Mark has to be less than 100")

elif mark >= 32:
    print("Passed")

else:
    print("Failed")