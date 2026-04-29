palavra = input("Digite: ")

# quantidade = 0
# vogal = ["a", "e", "i", "o", "u"]

# for i in palavra:
#     if i in vogal:
#         quantidade += 1

vogal_a = 0

for i in palavra:
    if i == "a":
        vogal_a += 1
        dict_A = {"a": vogal_a}


        print(dict_A)
