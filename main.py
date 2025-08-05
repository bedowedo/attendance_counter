# this script calculates how many more times you can skip your classes!!

# fixed variables
total = 100 
minimum = 75

# interchangable varibles
current = input("Enter your current attendance percentage: ")
current = int(current)
classes = input("Enter the total number of classes: ")
classes = int(classes)
counter = 0

per_skip = total/classes
print ("Percentage Per skip: ", per_skip)
while current > minimum:
    print("Counter:", counter)
    print("Current:", current)
    current = current - per_skip
    counter = counter + 1

current = current + per_skip
counter = counter - 1
print ("Final Current: ", current)
print ("Final counter (How many more times you can skip the class): ", counter)