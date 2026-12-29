def calculate_average(scores):
    if len(scores) == 0:
        raise ValueError("The scores list is empty.")
    return sum(scores) / len(scores)
try:
    grades = [15,11,8,20]
    print(calculate_average(grades))
except ValueError as err:
    print(f"Error handled: {err}")
    
    
 #   def calculate_average(scores):
   # if len(scores) == 0:
#        raise ValueError("The scores list is empty.")
#    return sum(scores) / len(scores)
#try:
   # grades = []
#    print(calculate_average(grades))
#except ValueError as err:
    #print(f"Error handled: {err}")