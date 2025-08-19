def calculate_discount(price, discount_percent):
   """This is to calculate the price of a good in which when the discount percentage is above or equal to 20 the discount applies else there is no discount"""
   if discount_percent >=20:
        discount_amount=price*(discount_percent/100)
        final_price=price-discount_amount
        return final_price
   else:
        return price
#Here we are promting the user to input the original price and discount percentage 
Original_price= float(input("Enter the price of the good:"))
discount_percent=float(input("Enter the percentagee discount of the item:"))
#calling the function
final_price=calculate_discount(Original_price, discount_percent)
if discount_percent >= 20:
    print(f"The final price after{discount_percent} % is {final_price}.")
else:
    print(f"There is no discount hence your price is {final_price}")


