def movie(ticketprice,ticketquantity):
     total=(ticketprice*ticketquantity) 
     if (total>2000):
         print("YOU GOT COKE+POPCORN")
     elif(total>1500):
         print("YOU GOT COKE")
     else:
         print("THANK YOU VISIT AGAIN")
movie(int(input('enter ticket price:')),int(input('enter number of tickets:')))