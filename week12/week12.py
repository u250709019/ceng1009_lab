# def combine_list(l1,l2):
#     combined = l1 + l2
#     print(combined)
#
# a = [1,2,3,4]
# b = ["red","yellow","green","blue"]
# combine_list(a,b)


# def print_common_elements(l1,l2):
#     for el in l1:
#         if el in l2:
#             print(el)
#
# a = [1,2,3,4,5]
# b = [4,5,6,7,8,9]
# print_common_elements(a,b)



# def reverse(l1):
#     l2 = l1[::-1]
#     if l2 == l1:
#         return print("polındrom")
#     else:
#         print("not polındrom")
#
# a = [1,2,3,2]
#
# reverse(a)



# def second_largest(lst):
#     en_buyuk = max(lst)
#     ikinci_buyuk = None
#
#     for sayi in lst:
#         if sayi != en_buyuk:
#             if ikinci_buyuk is None or sayi > ikinci_buyuk:
#                 ikinci_buyuk = sayi
#
#     return ikinci_buyuk



# def filter_range(lst):
#     return [x for x in lst if 10 <= x <= 50]
#
# filter_range([1,2,3,4,5,6,7,8,9,11,67,44])