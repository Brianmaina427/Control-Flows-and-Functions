def calculate_discount(price, discount_percent):
    
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price


try:
    # Prompt the user to enter the price and discount percentage
    original_price = float(input("Enter the original price of the item: "))
    discount_rate = float(input("Enter the discount percentage: "))
    
    # Calculate the final price using the function
    final_price_result = calculate_discount(original_price, discount_rate)
    
    # Check if a discount was applied and print the appropriate message
    if final_price_result == original_price:
        print(f"No discount applied. The final price is: ${original_price:.2f}")
    else:
        print(f"Discount applied. The final price is: ${final_price_result:.2f}")
        
except ValueError:
    print("Invalid input. Please enter valid numbers for price and discount.")
