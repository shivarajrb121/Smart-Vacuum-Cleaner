# 1. Creating a dictionary
# Using curly braces {} with key:value pairs
my_dict = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
print(f"Initial dictionary: {my_dict}")

# Using the dict() constructor
another_dict = dict(fruit="apple", color="red")
print(f"Another dictionary: {another_dict}")

# 2. Accessing values
# Accessing a value by its key
name = my_dict["name"]
print(f"Name: {name}")

# Using the .get() method (safer for non-existent keys)
country = my_dict.get("country", "Unknown")
print(f"Country: {country}")

# 3. Modifying values
# Updating an existing value
my_dict["age"] = 31
print(f"Dictionary after updating age: {my_dict}")

# Adding a new key-value pair
my_dict["occupation"] = "Engineer"
print(f"Dictionary after adding occupation: {my_dict}")

# 4. Deleting elements
# Deleting a specific key-value pair using del
del my_dict["city"]
print(f"Dictionary after deleting city: {my_dict}")

# Deleting a key-value pair and returning its value using .pop()
removed_occupation = my_dict.pop("occupation")
print(f"Removed occupation: {removed_occupation}")
print(f"Dictionary after popping occupation: {my_dict}")

# Clearing all items from the dictionary
my_dict.clear()
print(f"Dictionary after clearing: {my_dict}")