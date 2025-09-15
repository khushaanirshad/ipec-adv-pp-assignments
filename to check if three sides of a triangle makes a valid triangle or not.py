side_1=int(input("Enter the length of the first side: "))
side_2=int(input("Enter the length of the second side: "))
side_3=int(input("Enter the length of the third side: "))
if (side_1 + side_2 > side_3) and (side_2 + side_3 > side_1) and (side_1 + side_3 > side_2):
    print("The sides form a valid triangle.")
else:
    print("The sides do not form a valid triangle.")    