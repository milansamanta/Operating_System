from collections import deque

def fcfs_scheduling(processes):
    """First-Come, First-Served Scheduling Algorithm"""
    processes.sort(key=lambda x: x['arrival_time'])
    time = 0
    schedule = []
    for process in processes:
        if time < process['arrival_time']:
            time = process['arrival_time']
        schedule.append((process['name'], time, time + process['duration']))
        time += process['duration']
    return schedule

def sjf_scheduling(processes):
    """Shortest Job First Scheduling Algorithm"""
    processes.sort(key=lambda x: (x['arrival_time'], x['duration']))
    time = 0
    schedule = []
    while processes:
        available_processes = [p for p in processes if p['arrival_time'] <= time]
        if available_processes:
            next_process = min(available_processes, key=lambda x: x['duration'])
            schedule.append((next_process['name'], time, time + next_process['duration']))
            time += next_process['duration']
            processes.remove(next_process)
        else:
            time = min(processes, key=lambda x: x['arrival_time'])['arrival_time']
    return schedule

def srtf_scheduling(processes):
    """Shortest Remaining Time First Scheduling Algorithm"""
    processes = sorted(processes, key=lambda x: x['arrival_time'])
    time = 0
    schedule = []
    remaining_processes = {p['name']: p['duration'] for p in processes}
    while remaining_processes:
        available_processes = [p for p in processes if p['arrival_time'] <= time and p['name'] in remaining_processes]
        if available_processes:
            next_process = min(available_processes, key=lambda x: remaining_processes[x['name']])
            schedule.append((next_process['name'], time, time + 1))
            remaining_processes[next_process['name']] -= 1
            if remaining_processes[next_process['name']] == 0:
                del remaining_processes[next_process['name']]
            time += 1
        else:
            time += 1
    n, i = len(schedule), 0
    while i < n - 1:
        if schedule[i][0] == schedule[i + 1][0]:
            schedule[i] = (schedule[i][0], schedule[i][1], schedule[i + 1][2])
            schedule.pop(i + 1)
            n -= 1
        else:
            i += 1
    return schedule

def priority_scheduling(Processes):
    """Priority Scheduling Algorithm"""
    processes = Processes.copy()
    processes.sort(key=lambda x: (x['arrival_time'], x['priority']))
    time = 0
    schedule = []
    while processes:
        available_processes = [p for p in processes if p['arrival_time'] <= time]
        if available_processes:
            next_process = min(available_processes, key=lambda x: x['priority'])
            schedule.append((next_process['name'], time, time + next_process['duration']))
            time += next_process['duration']
            processes.remove(next_process)
        else:
            time = min(processes, key=lambda x: x['arrival_time'])['arrival_time']
    return schedule

def rr_scheduling(processes, quantum=2):
    """Round Robin Scheduling Algorithm"""


    processes = sorted(processes, key=lambda x: x['arrival_time'])
    time = 0
    schedule = []
    queue = deque()
    remaining_processes = {p['name']: p['duration'] for p in processes}
    i = 0

    def add_ready_processes(time):
        nonlocal i
        while i < len(processes) and processes[i]['arrival_time'] <= time:
            if processes[i]['name'] in remaining_processes:
                queue.append(processes[i])
            i += 1

    while remaining_processes or queue:

        add_ready_processes(time)

        if queue:
            current_process = queue.popleft()
            exec_time = min(quantum, remaining_processes.get(current_process['name'], 0))
            if exec_time != 0:
                schedule.append((current_process['name'], time, time + exec_time))
            for _ in range(exec_time):
                time += 1
                add_ready_processes(time)
            remaining_processes[current_process['name']] -= exec_time
            

            if remaining_processes[current_process['name']] > 0:
                queue.append(current_process)
            else:
                del remaining_processes[current_process['name']]
        else:
            time += 1
            add_ready_processes(time)

    return schedule

# def main():
#     # Example usage
#     processes = [
#         {'name': 'P1', 'arrival_time': 0, 'duration': 8},
#         {'name': 'P2', 'arrival_time': 1, 'duration': 4},
#         {'name': 'P3', 'arrival_time': 2, 'duration': 9},
#         {'name': 'P4', 'arrival_time': 3, 'duration': 5},
#     ]

#     fcfs_schedule = fcfs_scheduling(processes.copy())
#     sjf_schedule = sjf_scheduling(processes.copy())

#     print("FCFS Schedule:", fcfs_schedule)
#     print("SJF Schedule:", sjf_schedule)
# main()


def preemtive_average_waiting_time(processes, schedule):
    """Calculate average waiting time for preemptive scheduling algorithms"""
    for process in processes:
        arrival_time = process['arrival_time']
        end_time = 0
        for entry in schedule:
            if entry[0] == process['name']:
                end_time = entry[2]
        process['waiting_time'] = end_time - arrival_time - process['duration']
    return sum(p['waiting_time'] for p in processes)/len(processes)

def non_preemtive_average_waiting_time(processes, schedule):
    """Calculate average waiting time for non preemptive scheduling algorithms"""
    for process in processes:
        arrival_time = process['arrival_time']
        end_time = 0
        for entry in schedule:
            if entry[0] == process['name']:
                end_time = entry[2]
                break
        process['waiting_time'] = end_time - arrival_time - process['duration']
    return sum(p['waiting_time'] for p in processes)/len(processes)
