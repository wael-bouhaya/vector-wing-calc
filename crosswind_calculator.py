import math

def validate_input(prompt):
    """Checks user's input for degree headings."""

    while True:
        try:
            degree = float(input(prompt))
            if degree < 0 or degree > 360:
                print("Degree heading must be between 0 and 360.")
                continue
            return degree
        except ValueError:
            print("Invalid input. Degree heading must be a number.")

def get_wind_speed():
    """Gets and validates wind speed input."""

    while True:
        try:
            wind_speed = float(input("Enter wind speed in knots: "))
            if wind_speed < 0:
                print("Wind speed cannot be negative.")
                continue
            return wind_speed
        except ValueError:
            print("Invalid input. Wind speed must be a number.")

def crosswind_calculations():
    """Calculates crosswind and headwind components based on wind speed and direction."""
    
    wind_speed = get_wind_speed()
    wind_direction = validate_input("Enter wind direction (0-360): ")
    runway_heading = validate_input("Enter runway heading (0-360): ")

    # Calculates the angle difference between wind and runway
    wind_rad = math.radians(wind_direction - runway_heading)
    
    # Sine gives perpendicular component (crosswind)
    crosswind_component = wind_speed * math.sin(wind_rad)

    # Cosine gives parallel component (headwind/tailwind)
    headwind_component = wind_speed * math.cos(wind_rad)

    return crosswind_component, headwind_component

def check_safety(crosswind_component):
    """Checks if the crosswind component is within safe limits."""

    while True:
        try:
            safe_limit = float(input("Enter the safe crosswind limit in knots: "))
            if safe_limit < 0:
                print("Safe limit cannot be negative.")
                continue
            if abs(crosswind_component) > safe_limit:
                print("Warning: Crosswind component exceeds safe limits!")
            else:
                print("Crosswind component is within safe limits.")
            break
        except ValueError:
            print("Invalid input. Safe limit must be a number.")

def display_dashboard(crosswind_component, headwind_component):
    """Displays a dashboard with calculated wind components and safety status."""
    
    print("\n=== Wind Component Dashboard ===")

    if crosswind_component is None:
        print("No results available.")
        print("Please run option 1 to calculate wind components first.")
        return
    
    # Positive crosswind = wind from the right else from the left
    side = "right" if crosswind_component > 0 else "left"
    print(f"Crosswind Component: {abs(crosswind_component):.2f} knots from the {side}")

    # Negative headwind = tailwind else headwind
    if headwind_component >= 0:
        print(f"Headwind Component: {headwind_component:.2f} knots")
    else:
        print(f"Tailwind Component: {abs(headwind_component):.2f} knots")

    check_safety(crosswind_component)
    print("=" * 32)

def main():
    """Runs the CLI Menu for calculating and reviewing wind components."""

    # Stores the most recent calculation so it can be reused
    # without asking for inputs again
    last_crosswind = None
    last_headwind = None

    while True:
        print("\n" + "="*40)
        print("Vector Wing - Crosswind Calculator")
        print("="*40)

        # Displays status of last calculation
        status = "Available" if last_crosswind is not None else "None"
        print(f"Last calculation: {status}")

        print("1. Calculate Wind Components")
        print("2. Display Dashboard - Last Calculation Results")
        print("3. Exit")
        print("="*40)

        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            last_crosswind, last_headwind = crosswind_calculations()
            print("\nCalculation completed successfully.")
            print("Select option 2 to display the results.")
        elif choice == "2":
            display_dashboard(last_crosswind, last_headwind)
        elif choice == "3":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()