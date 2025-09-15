record={'Shiv':98, 'Krishna':98, 'Durga':100, 'Kaveri':50, 'Rudra':71, 'Jack':35, 'Soumaya':47, 'Ritu':69, 'Saraswati':90, 'Sibbu':82}
name=input("Enter the student's name: ")


# Checking if student's name is present or not and displaying the correct message
if name in record:
    print("{}'s marks : {}".format(name, record[name]))
else:
    print("Student not found")