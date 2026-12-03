s = "roygbv"
a = list(s)
waypoint = list(input("input: "))

step = 0
found = 0
ts = []

for i in range(len(waypoint)):
    while True:
        found = (found + 1) % len(a)
        step += 1

        if waypoint[i] == a[found]:
            ts.append(step)
            step = 0
            break

print(ts)
print("Total distance:", sum(ts))
