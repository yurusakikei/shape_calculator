def square (number1):
  areasquare = number1**2
  print(areasquare)

def rectangle (number1, number2):
  arearectangle = number1*number2
  print(arearectangle)
  
def triangle (number1, number2):
  areatriangle = number1*number2/2
  print(areatriangle)
  
def circle (number1):
  areacircle = 3.14*(number1**2)
  print(areacircle)
  
def kite (number1, number2):
  areakite = number1*number2/2
  print(areakite)

def trapezium (number1, number2, number3):
  areatrapezium =  (number1+number2)*number3/2
  print(areatrapezium)

while True:
  print('1.Square')
  print('2.Rectangle')
  print('3.Triangle')
  print('4.Circle')
  print('5.Kite')
  print('6.Trapezium')
  print('7.Exit')
  shape = int(input("Choose a shape:"))
  if shape == 1:
    ss = int(input("Please enter square side: "))
    square(ss)
  elif shape == 2:
    rs1 = int(input("Please enter rectangle width: "))
    rs2 = int(input("Please enter rectangle length: "))
    rectangle(rs1, rs2)
  elif shape == 3:
    ts1 = int(input("Please enter triangle base: "))
    ts2 = int(input("Please enter triangle height: "))
    triangle(ts1, ts2)
  elif shape == 4:
    cr = int(input("Please enter circle radius: "))
    circle(cr)
  elif shape == 5:
    kd1 = int(input("Please enter the first diagonal: "))
    kd2 = int(input("Please enter the second diagonal: "))
    kite(kd1, kd2)
  elif shape == 6:
    tr1 = int(input("Please enter one of the trapezium side: "))
    tr2 = int(input("Please enter the other trapezium side: "))
    tr3 = int(input("Please enter trapezium height: "))
    trapezium(tr1, tr2, tr3)
  elif shape == 7:
    print("Thank you for using our app!")
    break
  
# trapezium(number1,number2,number3)
# kite(number1, number2)
# circle(number1)
# triangle(number1, number2)
# rectangle(number1, number2)

