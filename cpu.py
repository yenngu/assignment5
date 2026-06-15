print("CPU SCHEDULER SIMULATOR")

n = int(input("Enter number of processes: "))

procs = []

# input data
for i in range(n):
    print(f"\n--- Data Entry for Process P{i+1} ---")

    arr = int(input(f"Enter Arrival Time for P{i+1}: "))
    burst = int(input(f"Enter Burst Time for P{i+1}: "))

    procs.append([f"P{i+1}", arr, burst])

print("\nFCFS SIMULATION")

time = 0
totalWait = 0
totalTurn = 0

print("Gantt Chart Timeline:")

for i in range(n):
    name = procs[i][0]
    arr = procs[i][1]
    burst = procs[i][2]

    # cpu idle
    if time < arr:
        time = arr

    start = time
    time += burst

    finish = time
    turn = finish - arr
    wait = turn - burst

    totalWait += wait
    totalTurn += turn

    print(f" | Time {start} to {finish} -> {name} runs")

print(f"\nAverage Waiting Time (FCFS): {totalWait / n:.2f}")
print(f"Average Turnaround Time (FCFS): {totalTurn / n:.2f}")

print("\nSJF SIMULATION")

time = 0
totalWait = 0
totalTurn = 0

done = [False] * n
doneCount = 0

print("Gantt Chart Timeline:")

while doneCount < n:

    shortest = -1
    minBurst = 999999

    # find shortest
    for i in range(n):
        arr = procs[i][1]
        burst = procs[i][2]

        if arr <= time and done[i] == False:
            if burst < minBurst:
                minBurst = burst
                shortest = i

    # no process ready
    if shortest == -1:
        time += 1

    else:
        name = procs[shortest][0]
        arr = procs[shortest][1]
        burst = procs[shortest][2]

        start = time
        time += burst

        finish = time
        turn = finish - arr
        wait = turn - burst

        totalWait += wait
        totalTurn += turn

        done[shortest] = True
        doneCount += 1

        print(f" | Time {start} to {finish} -> {name} runs")

print(f"\nAverage Waiting Time (SJF): {totalWait / n:.2f}")
print(f"Average Turnaround Time (SJF): {totalTurn / n:.2f}")

print("\nROUND ROBIN SIMULATION")

quantum = 4
time = 0
totalWait = 0
totalTurn = 0

remain = []

# copy bursts
for i in range(n):
    remain.append(procs[i][2])

queue = []
doneCount = 0

# start queue
for i in range(n):
    if procs[i][1] <= time:
        queue.append(i)

print("Gantt Chart Timeline:")

while doneCount < n:

    # queue empty
    if len(queue) == 0:
        time += 1

        for i in range(n):
            if procs[i][1] == time:
                queue.append(i)

        continue

    cur = queue.pop(0)

    name = procs[cur][0]
    arr = procs[cur][1]
    burst = procs[cur][2]

    start = time

    if remain[cur] <= quantum:

        time += remain[cur]
        remain[cur] = 0

        finish = time
        turn = finish - arr
        wait = turn - burst

        totalWait += wait
        totalTurn += turn
        doneCount += 1

    else:
        time += quantum
        remain[cur] -= quantum

    print(f" | Time {start} to {time} -> {name} runs")

    # add arrivals
    for i in range(n):
        if procs[i][1] > start and procs[i][1] <= time and i != cur:
            if remain[i] > 0 and i not in queue:
                queue.append(i)

    # put back
    if remain[cur] > 0:
        queue.append(cur)

print(f"\nAverage Waiting Time (RR): {totalWait / n:.2f}")
print(f"Average Turnaround Time (RR): {totalTurn / n:.2f}")