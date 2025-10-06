def power_rule():
    # Get user input
    try:
        coefficient = float(input("Enter the coefficient of x: "))
        power = float(input("Enter the power to raise x: "))
        x_co = float(input("Enter the x-coordinate of the point where you would like to calculate the gradient: "))
        
        # Apply power rule:
        new_coefficient = coefficient * power
        new_power = power - 1
        
        # Calculate gradient at x_co
        gradient = new_coefficient * (x_co ** new_power)
        
        # Format the polynomial strings
        if power == 0:
            poly = f"{coefficient}"
            deriv = "0"
        elif power == 1:
            poly = f"{coefficient}x"
            deriv  = f"{new_coefficient}"
        else:
            poly = f"{coefficient}x{power}"
            deriv  = f"{new_coefficient}x{new_power}"
        
        # Print results
        print(f"The derivative of the polynomial {poly} is {deriv}")
        print(f"The gradient at x = {x_co} is {gradient}")
        
    except ValueError:
        print("Please enter a valid numerical value.")

power_rule()