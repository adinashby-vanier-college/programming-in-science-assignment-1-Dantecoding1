# Function 1: Using Python built-in functions
# This function should take three numbers as input and return their max.
def built_in_functions_max(num1, num2, num3):
    # TODO: Implement this function
    return max(num1, num2, num3)
    

# Function 2: Using Python built-in functions
# This function should take three numbers as input and return their min.
def built_in_functions_min(num1, num2, num3):
    return min(num1, num2, num3)
      
  

# Function 3: Conditional Statements – The If Statement
# This function should check if a number is positive, negative, or zero and return the corresponding message.
def check_number(number):
    if number > 0:
        return("Positive")
    elif number == 0:
        return("Zero")
    else:
        return("Negative")
    
    # TODO: Implement this function
    pass  # Replace with your code

# Function 4: For Loop – Making a Star Shape
# This function should return a string representing a star shape.
def star_shape(rows):
    shape = ''
    if rows >= 1:
        for i in range(rows):
            shape += str( (i+1) * "*")
            shape += '\n'
    return shape.rstrip()
# Function 5: While Loop – Counting Multiples of 3
# This function should return a list of numbers from 1 to limit, replacing multiples of 3 with "Multiple of 3".
def count_multiples_of_3(limit):
   count = ''
   x = 0 
   while x < limit:
       multiple = ((x+1) % 3) 
       while multiple != 0 and x < limit:
          count += str(x + 1) + "\n"
          x += 1
          multiple = ((x+1) % 3)
       if multiple == 0 and x < limit:
           count += "Multiple of 3\n"
           x += 1
   return str(count.rstrip())
   
   

# Function 6: Sum of Even Numbers in a Range
# This function should calculate and return the sum of even numbers within a given range.
def sum_of_even_numbers(start, end):
    if start > end:
        start, end = end, start
    if start % 2 != 0:
        start += 1
    total = 0
    x = start
    while x <= end:
        total += x
        x += 2
    return total


