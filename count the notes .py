#taking total amount as input form user
Amount = int(input("please enter the amount for withdraw"))

# Calculating the numbers
note1 = Amount //100
note2 = (Amount%100)//50
note3 = ((Amount%100)%50)//10
print("notes of 100 rupees: ",note1)
print("notes of 50 rupees: ",note2)
print("notes of 10 rupees: ",note3)