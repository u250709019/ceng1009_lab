# def divide(a, b):
#     try:
#         print("Başlıyor")
#         result = a / b
#         print("Sonuç:", result)
#     except ZeroDivisionError:
#         print("Sıfıra bölünemez!")
#     print("Bitti")
#
# divide(10, 4)
# divide(5, 0)


# def readposint():
#     while True:
#         num = input("Enter a number: ")
#         try:
#             num2 = int(num)
#             if num2 > 0:
#                 return num2
#             else:
#                 print("Enter a positive number")
#         except ValueError:
#             print("it is not a number")
#
# readposint()


# def calculate(text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "Hatalı"
#     op = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             return a + b
#         elif op == "-":
#             return a - b
#         elif op == "*":
#             return a * b
#         elif op == "/":
#             return a / b
#         else:
#             return "unknown process"
#     except ValueError:
#         return "Enter an intiger"
#     except ZeroDivisionError:
#         return "can't divide by zero"
#
# while True:
#     text = input("Operation (To quit press q): ")
#     if text == "q":
#         break
#     print(calculate(text))


# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#
#     except IndexError:
#         print("IndexError")
#     except ZeroDivisionError:
#         print("ZeroDivisionError")
#     else:
#         print("result", result)
#     finally:
#         print("process done")
#
# nums = [4,0,5]
#
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)


prices = {"elma": 10, "muz": 15, "armut": 20}
cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}

def totalcost(prices, cart):
    total = 0
    for items in cart:
        try:
            quantity = int(cart[items])
            total = total + prices[items] * quantity
        except ValueError:
            print("Please enter a valid cart item")
        except KeyError:
            print("Key not found")
    return total

print("total cost is", totalcost(prices, cart))

