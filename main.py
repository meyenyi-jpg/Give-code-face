# Mobile Money Fee Calculator

Balance = 15345
Limit = 13000

# Ask the user how much they want to send
Amount = float(input("How much do you want to send?: GH₵"))

# Check if the amount is valid
if Amount <= 0:
    print("Invalid amount. Please enter an amount above zero.")

elif Amount > Balance:
    print("Insufficient balance!")

elif Amount > Limit:
    print("You have exceeded the maximum transfer limit of GH₵13,000.")

else:
   # Set different fees depending on the transfer amount
    if Amount <= 1000:
        Fee = Amount * 0.01

    if Amount > 1000 and Amount <= 5000:
        Fee = Amount * 0.02

    else:
        Fee = Amount * 0.03

 # Calculate the total amount
    Total = Amount + Fee

 # Check if the total exceeds the available balance
    if Total > Balance:
        print("Insufficient balance to cover the transfer and fee!")

    else:
 # Display the results
         print("Transfer amount: GH₵", Amount)
         print("Transfer fee: GH₵", Fee)
         print("Total amount: GH₵", Total)
        
