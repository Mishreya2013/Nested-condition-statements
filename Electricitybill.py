units=int(input("Enter the number of units you have comsumed:"))
if (units < 50):
  amount= units * 2.60
  surcharge= 25

elif  (units <= 100):
 amount= 130 + ((units - 50 ) * 3.25)
 surcharge=35

elif (units <= 150):
 amount= 130+ 162.52 + (units -100) *5.26
 surcharge=45

amount= 130 + 162.50 + 526 + ((units-50)*8.45)
surcharge=75

total=amount+surcharge
print("\nElectric Bill=%.2f" %total) 

