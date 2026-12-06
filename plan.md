START

    SET Balance = 15345
    SET Limit = 13000

    INPUT Amount

    IF Amount <= 0 THEN
        DISPLAY "Invalid amount. Please enter an amount above zero."

    ELSE IF Amount > Limit THEN
        DISPLAY "You have exceeded the maximum transfer limit of GH₵13,000."

    ELSE IF Amount > Balance THEN
        DISPLAY "Insufficient balance!"

    ELSE
        IF Amount <= 1000 THEN
            Fee = Amount * 0.01

        ELSE IF Amount > 1000 AND Amount <= 5000 THEN
            Fee = Amount * 0.02

        ELSE
            Fee = Amount * 0.03

        END IF

        Total = Amount + Fee

        IF Total > Balance THEN
            DISPLAY "Insufficient balance to cover the transfer and fee!"

        ELSE
            DISPLAY "Transfer amount:", Amount
            DISPLAY "Transfer fee:", Fee
            DISPLAY "Total amount:", Total

        END IF
    END IF

END
