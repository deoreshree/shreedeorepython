# Q7. Import Methods

# 1. Importing the entire math module
import math

# Using math.pow()
result1 = math.pow(2, 4)
print("Using 'import math':")
print("2 raised to the power 4 =", result1)

# 2. Importing only sqrt from math
from math import sqrt

# Using sqrt()
result2 = sqrt(25)
print("\nUsing 'from math import sqrt':")
print("Square root of 25 =", result2)

# 3. Importing math module with an alias
import math as m

# Using factorial()
result3 = m.factorial(5)
print("\nUsing 'import math as m':")
print("Factorial of 5 =", result3)

# Different Import Methods:
# 1. import math
#    - Imports the entire module.
#    - Functions are accessed using math.function_name().

# 2. from math import sqrt
#    - Imports only the specified function.
#    - Function can be used directly without module name.

# 3. import math as m
#    - Imports the module with a shorter alias.
#    - Useful when module names are long.