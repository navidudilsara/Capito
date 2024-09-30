# Assume minutes is input as a string and needs to be converted to an integer
input_minutes = "65"  # Example input (could be from a user)
minutes = []

# Try to convert and validate minutes
try:
    minute_value = int(input_minutes)  # Convert to integer
    if 0 <= minute_value <= 59:  # Check if within range
        minutes.append(f"{minute_value:02}")  # Format to two digits and add to the list
    else:
        raise ValueError("Minutes must be between 0 and 59")
except ValueError as e:
    print(f"Invalid input for minutes: {e}")
    minutes.append("00")  # Default to "00" if input is invalid

# Output the result
print("Formatted minutes:", minutes)  # Output: Formatted minutes: ['00'] if input is invalid
