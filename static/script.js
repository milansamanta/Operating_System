const add_button = document.querySelector('.add');
let job_count = 2;

add_button.addEventListener('click', () => {
    const jobs_container = document.querySelector('.jobs');
    const div = document.createElement('div');
    div.className = 'row mb-2 job';
    div.innerHTML = `
        <div class="col name">
            <input type="text" class="form-control" placeholder="Job name" value="P${job_count++}">
        </div>
        <div class="col arrival">
            <input type="number" class="form-control" placeholder="Arrival time" min="0" value="0">
        </div>`

        if(document.querySelector('.calculate').id === 'priority'){
            div.innerHTML += `<div class="col priority">
                <input type="number" class="form-control" placeholder="Priority" min="1" value="1">
            </div>`;
        }

        div.innerHTML += `<div class="col duration">
            <input type="number" class="form-control" placeholder="Duration" min="1" value="1">
        </div>
        <div class="col-1 d-flex">
            <button type="button" class="btn btn-danger fw-bold ms-auto remove">X</button>
        </div>
        `;
    jobs_container.appendChild(div);
    setup_remove_buttons();
    // console.log(gather_jobs());
});

document.querySelector('.calculate').addEventListener('click', () => {
    const jobs = gather_jobs();
    let body = {processes: jobs, algorithm: document.querySelector('.calculate').id};
    if (document.querySelector('.calculate').id === 'rr')
        body['time_quantum'] = parseInt(document.querySelector('#time_quantum').value);
    fetch('/get_result', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(body)
    }).then(response => response.json())
    .then(data => {
        console.log(data);
        // const result_container = document.querySelector('.result');
        // result_container.innerHTML = data['schedule'];
        append_result(data);
    })
    .catch(error => {
        console.error('Error:', error);
    });
});

setup_remove_buttons();

function remove_job(element) {
    console.log(element.parentElement.parentElement);
    element.parentElement.parentElement.remove();
}

function setup_remove_buttons() {
    for (const remove_button of document.querySelectorAll('.remove')) {
        remove_button.addEventListener('click', () => {
            remove_job(remove_button);
        });
    }
}


function gather_jobs() {
    const jobs = [];
    document.querySelectorAll('.job').forEach(job_element =>{
        const name = job_element.querySelector('.name input').value;
        const arrival = parseInt(job_element.querySelector('.arrival input').value);
        const duration = parseInt(job_element.querySelector('.duration input').value);
        if (document.querySelector('.calculate').id === 'priority'){
            const priority = parseInt(job_element.querySelector('.priority input').value);
            jobs.push({name: name, arrival_time: arrival, duration: duration, priority: priority});
        }
        else{
            jobs.push({name: name, arrival_time: arrival, duration: duration});
        }
    });
    console.log(jobs);
    return jobs;
}

function append_result(result){
    console.log(result);
    const schedule = result['schedule'];
    const result_container = document.querySelector('.result');
    result_html ='';
    result_html += `<h3 class="text-center">Gantt Chart</h3><table class="table table-light table-striped-columns d-flex justify-content-center"><tr>`;
    if (schedule.length === 0){
        result_container.innerHTML = '<h3>No jobs to schedule</h3>';
        return;
    }
    result_html += `<td class="p-0">
            <span class="fs-6 bg-secondary text-white time-start">${schedule[0][1]}</span>
            <span class="mx-2 fs-4 job-name">${schedule[0][0]}</span>
            <span class="fs-6 bg-secondary text-white time-end">${schedule[0][2]}</span>
        </td>`;
    for (let i = 1; i < schedule.length; i++){
        result_html += `<td class="p-0">
            <span class="mx-2 fs-4 job-name">${schedule[i][0]}</span>
            <span class="fs-6 bg-secondary text-white time-end">${schedule[i][2]}</span>
        </td>`;
    }
    result_html += `</tr></table>`;
    result_html += `<h3>Average Waiting Time: ${result['wait']}</h3>`;
    result_container.innerHTML = result_html;
}