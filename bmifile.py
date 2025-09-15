# To calculate the BMi: 
#Get users input : Name , height, weight 
#Weight (kg): Your weight in kilograms (kg).
#Height (m): Your height in meters (m).
#BMI = weight (kg) / (height in meters)² 
#Less than 18.5 = Underweight
#18.5 – 24.9 = healthy (normal)
#25 – 29.9 = Overweight
#30 – 34.9 = Obese (Class 1)
#35 – 39.9 = Obese (Class 2)
#40 or more = Severely Obese (Class 3)
#save data into csv file 

import csv

def bmi():
  try:
    name = input("Name & Surname    : ")
    weight = float(input("Weight (kg) : "))
    height = float(input("Height (m)  : "))
    bmi_value = weight / height ** 2
  except ValueError:
    print("Invalid Input : Whole numbers Only ")
    return 
  
  if bmi_value < 18.5:
    category = "underweight"
  elif bmi_value <= 24.9:
    category = "Normal"
  elif bmi_value <= 29.9:
    category = "Overweight"
  elif bmi_value <= 34.9:
    category = "Obese Class 1 "
  elif bmi_value <= 39.9:
    category = "Obese Class 2 "
  else:
    category = "Severely Obese Class 3 "
  
  return name, weight, height, bmi_value, category

#Store data 
with open(bmi, "w") as my_BMI_data:
  writer = csv.writer()
  writer.writerow([name, height, bmi_value, category])

bmi()
  
  


