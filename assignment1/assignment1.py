#task 1

def hello():
    return "Hello!"



print(hello())

# Task 2

def greet(name):
    return f"Hello, {name}!"

print(greet("Alice"))


# Task 3
def calc(num1, num2, operation="multiply"):
    try:
        if operation == "add":
            return num1 + num2
        elif operation == "subtract":
            return num1 - num2
        elif operation == "multiply":
            return num1 * num2
        elif operation == "divide":
            return num1 / num2
        elif operation == "modulo":
            return num1 % num2
        elif operation == "int_divide":
            return num1 // num2
        elif operation == "power":
            return num1 ** num2
    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return "You can't multiply those values!"
    
    print(calc(5, 6))


    # Task 4

def data_type_conversion(value, data_type):
    try:
        if data_type == "int":
            return int(value)
        elif data_type == "float":
            return float(value)
        elif data_type == "str":
            return str(value)
    except ValueError:
        return f"You can't convert {value} into a {data_type}."
    


    print(data_type_conversion("110", "int"))
print(data_type_conversion("3.14", "float"))
print(data_type_conversion(100, "str"))
print(data_type_conversion("nonsense", "float"))


# Task 5

def grade(*args):
    try:
        average = sum(args) / len(args)

        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"
    except TypeError:
        return "Invalid data was provided."
    


    print(grade(75, 85, 95))

    # Task 6

def repeat(string, count):
    result = ""

    for i in range(count):
        result += string

    return result

print(repeat("up,", 4))


# Task 7

def student_scores(option, **kwargs):
    if option == "best":
        return max(kwargs, key=kwargs.get)

    elif option == "mean":
        return sum(kwargs.values()) / len(kwargs)
    
    print(student_scores("best", Alice=90, Bob=85, Charlie=95))
    print(student_scores("mean", Alice=90, Bob=85, Charlie=95))

    # Task 8

def titleize(text):
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]

    words = text.split()

    for i, word in enumerate(words):
        if i == 0 or i == len(words) - 1:
            words[i] = word.capitalize()
        elif word in little_words:
            words[i] = word.lower()
        else:
            words[i] = word.capitalize()

    return " ".join(words)

print(titleize("war and peace"))
print(titleize("the lord of the rings"))


# Task 9

def hangman(secret, guess):
    result = ""

    for letter in secret:
        if letter in guess:
            result += letter
        else:
            result += "_"

    return result

print(hangman("alphabet", "ab"))
print(hangman("hello", "el"))


# Task 10

def pig_latin(text):
    vowels = "aeiou"
    words = text.split()
    result = []

    for word in words:
        if word[0] in vowels:
            result.append(word + "ay")

        elif word.startswith("qu"):
            result.append(word[2:] + "quay")

        else:
            i = 0
            while i < len(word) and word[i] not in vowels:
                if word[i:i+2] == "qu":
                    i += 2
                    break
                i += 1

            result.append(word[i:] + word[:i] + "ay")

    return " ".join(result)

print(pig_latin("apple"))
print(pig_latin("banana"))
print(pig_latin("queen"))
print(pig_latin("the quick brown fox"))