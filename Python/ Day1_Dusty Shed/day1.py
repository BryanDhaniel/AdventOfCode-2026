commands={}
while True:
    num = (input("Enter number: "))

    if num == "q":
        break

    if num in commands:
        commands[num] += 1
    else:
        commands[num] = 1

print(commands)
top_3 = []
for key, value in commands.items():

    if len(top_3) < 3:
        top_3.append((key, value))

    else:
        min_index = 0

        for i in range(1, 3):
            if top_3[i][1] < top_3[min_index][1]:
                min_index = i

        if value > top_3[min_index][1]:
            top_3[min_index] = (key, value)

print(top_3)
ori = 1
for i in range(3):
    ori *= int(top_3[i][0])
print(ori)
