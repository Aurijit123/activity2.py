celcius=float(input("Enter temperature in celcius:  "))
farenheit=(celcius*9/5)+32
print("Temperature in celcius",celcius)
print("Temperature in farenheit",farenheit)


age=12
month=age*12
print('Month is=',month)


r=float(input("Enter Rdius"))
pi=3.1416
area=pi*r*r
peri=2*pi*r
print(area)
print(peri)

b1=float(input("Enter b1"))
b2=float(input("Enter b2"))
h=float(input("Enter height"))
t=((b1+b2)*h)/2
print(t)

customer_name=input("customer name: ")
customer_id=int(input("customer name: "))
customer_amount=float(input("customer name: "))
active_customer=True
shipping_charge=float(input("shipping charge"))
total_bill=customer_amount+shipping_charge
print("\n====Shipping Bill====")
print("Customer Name:",customer_name)
print("customer id:",customer_id)
print("customer amount:",customer_amount)
print("total bill:",total_bill)
