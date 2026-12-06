# Give-code-face
Name: Maame Efua Yenyi
Cohort: A
Chosen brief: Mobile money fee calculator

# How to run main.py
1. Open the app
2. Input the amount you want to send
3. Click the calculate button
4. Wait for the app to display your total amount which is how much you’re sending plus the fees.

# Link
https://cedi-transfer-fee-guide.lovable.app

# Test Table
| Input | Code Chef output | Web app output | Match? |
|-------|------------------|----------------|--------|
| 0 | Invalid amount, please enter an amount above zero. | Invalid amount, please enter an amount above zero. | Yes |
| 5 | Transfer fee: GHC 0.15, Total amount: GHC 5.15 | Transfer fee: GHC 0.15, Total amount: GHC 5.15 | Yes |
| 13,000 | Transfer fee: GHC 390, Total amount: GHC 13390 | Transfer fee: GHC 390, Total amount: GHC 13390 | Yes |
| 14,000 | You have exceeded the maximum transfer limit of GHC 13,000. | You have exceeded the maximum transfer limit of GHC 13,000. | Yes |
| 20,000 | Insufficient balance! | Insufficient balance! | Yes |

# Reflection
I recognized from my original code the balance and the fee calculating structure, however, the ‘calculate’ button was introduced. No, the python answers matched the answers on the app. I knew this by checking it in the ‘codechef’ code editor and using the same variables used to test the app. Loveable used a box to display, which I didn't ask for but it wasn't unnecessary because I used it in the end. The app can be used by anyone and I would need to add an option for them to actually pay through the app, not just calculate their total.

Optional challenge: It worked. When I type something that isn't a number it says ‘ValueError: could not convert string to float: 'abc'’ when initially, it said ‘Error: "abc" is not a number’. 
