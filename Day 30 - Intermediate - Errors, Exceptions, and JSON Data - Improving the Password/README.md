# Day 30 - Errors, Exceptions and JSON Data: Improving the Password Manager
___
## Concepts Practised
___
- Catching Exceptions: The try catch except finally Pattern
- Raising Exceptions
- IndexError Handling
- KeyError Handling
- Write, read and update JSON data in the Password Manager

## Password Manager 2.0
___
![password_generate_2.gif](password_generate_2.gif)

### Errors
____
```python
#FileNotFound
with open ("a_file.txt") as file:
    file.read()

#KeyError
a_dictionary = {"key": "value"}
value = a_dictionary["non_existent_key"]

#IndexError
fruit_list = ["Apple", "Banana", "Pear"]
fruit = fruit_list[3]

#TypeError
text = "abc"
print(text + 5)


```
### Error Handling
```python
#FileNotFound
try:
    file = open("a_file.txt")
    a_dictionary = {"key": "value"}
    print(a_dictionary["key"])
except FileNotFoundError:
    file = open("a_file.txt", "w")
    file.write("Something")
except KeyError as error_message:
    print(f"The key {error_message} does not exist.")
else:
    content = file.read()
    print(content)
finally:
    raise TypeError("This is an error that I made up")
```

`JSON` Javascript Object Notation.
- Composed of Nested Lists and Dictionaries
- Key-Value paired data structure.

#### Accessing JSON:
```text
Write          Read           Update
─────────────────────────────────────────────
json.dump()    json.load()    json.update()
```
