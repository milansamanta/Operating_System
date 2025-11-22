from flask import Flask, render_template, redirect, request, jsonify
from helper import *

app = Flask(__name__)

@app.route('/')
def index():
    return redirect('/fcfs')

@app.route('/fcfs')
def fcfs():
    return render_template('fcfs.html')

@app.route('/sjf')
def sjf():
    return render_template('sjf.html')

@app.route('/srtf')
def srtf():
    return render_template('srtf.html')

@app.route('/priority')
def priority():
    return render_template('priority.html')

@app.route('/rr')
def rr():
    return render_template('rr.html')

@app.route('/get_result', methods=['POST'])
def get_result():
    data = request.get_json()
    try:
        processes = data['processes']
        algorithm = data['algorithm']
        print(algorithm, processes.copy())
        if algorithm == 'fcfs':
            schedule = fcfs_scheduling(processes.copy())
            wait = non_preemtive_average_waiting_time(processes, schedule)
        elif algorithm == 'sjf':
            schedule = sjf_scheduling(processes.copy())
            wait = non_preemtive_average_waiting_time(processes, schedule)
        elif algorithm == 'srtf':
            schedule = srtf_scheduling(processes.copy())
            wait = preemtive_average_waiting_time(processes, schedule)
        elif algorithm == 'priority':
            schedule = priority_scheduling(processes.copy())
            wait = non_preemtive_average_waiting_time(processes, schedule)
        elif algorithm == 'rr':
            schedule = rr_scheduling(processes.copy(), data['time_quantum'])
            wait = preemtive_average_waiting_time(processes, schedule)
        else:
            return jsonify({'error': 'Algorithm not implemented'}), 400
        return jsonify({'schedule': schedule, 'wait': wait}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    