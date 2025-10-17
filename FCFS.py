processes = [
    {'name': 'P1', 'arrival': 3, 'execute': 4},
    {'name': 'P2', 'arrival': 0, 'execute': 2},
    {'name': 'P3', 'arrival': 5, 'execute': 7},
    {'name': 'P4', 'arrival': 1, 'execute': 6},
    {'name': 'P5', 'arrival': 10, 'execute': 3},
    {'name': 'P6', 'arrival': 6, 'execute': 8}
]

processes.sort(key=lambda x: x['arrival'])

current_time = 0
results = []

for p in processes:
    name = p['name']
    arrival = p['arrival']
    execute = p['execute']

    if current_time < arrival:
        current_time = arrival

    start_time = current_time
    completion_time = start_time + execute
    waiting_time = start_time - arrival
    turnaround_time = completion_time - arrival

    current_time = completion_time

    results.append({
        'name': name,
        'arrival': arrival,
        'execute': execute,
        'service': start_time,
        'completion': completion_time,
        'waiting': waiting_time,
        'turnaround_time': turnaround_time
    })

total_waiting = sum(r['waiting'] for r in results)
n = len(results)
avg_waiting = total_waiting / n

print("P\tAT\tBT\tST\tWT")
for r in results:
    print(f"{r['name']}\t{r['arrival']}\t{r['execute']}\t{r['service']}\t{r['waiting']}")

print("\nAverage Waiting Time =", round(avg_waiting, 2))


print("\nGantt Chart:")
for r in results:
    print(f"{r['service']} [{r['name']}] {r['completion']}", end=" | ")
print()