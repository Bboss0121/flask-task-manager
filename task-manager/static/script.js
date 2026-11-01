// API base URL
const API_URL = '/api/tasks';

// DOM element references
const taskForm = document.getElementById('task-form');
const taskInput = document.getElementById('task-input');
const taskList = document.getElementById('task-list');

// Event listener: Load all tasks when the HTML page is fully loaded
document.addEventListener('DOMContentLoaded', fetchTasks);

// Event listener: Submit new task form
taskForm.addEventListener('submit', async (e) => {
    e.preventDefault(); // Prevent form from refreshing the web page
    const title = taskInput.value.trim();

    if (!title) return;

    try {
        // Send POST request to backend API with JSON body
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ title: title })
        });

        if (response.ok) {
            taskInput.value = ''; // Clear input field
            fetchTasks();         // Reload tasks list
        }
    } catch (error) {
        console.error('Error adding task:', error);
    }
});

// Function to fetch tasks from Python Flask backend
async function fetchTasks() {
    try {
        const response = await fetch(API_URL);
        const tasks = await response.json();
        renderTasks(tasks);
    } catch (error) {
        console.error('Error fetching tasks:', error);
    }
}

// Function to render task items dynamically inside the <ul> element
function renderTasks(tasks) {
    taskList.innerHTML = ''; // Clear current UI list

    if (tasks.length === 0) {
        taskList.innerHTML = '<li style="text-align:center; color:#888; padding:16px;">No tasks yet. Add one above!</li>';
        return;
    }

    tasks.forEach(task => {
        const li = document.createElement('li');
        li.className = `task-item ${task.completed ? 'completed' : ''}`;

        li.innerHTML = `
            <div class="task-content">
                <input
                    type="checkbox"
                    ${task.completed ? 'checked' : ''}
                    onchange="toggleTask(${task.id}, ${!task.completed})"
                />
                <span>${escapeHtml(task.title)}</span>
            </div>
            <button class="delete-btn" onclick="deleteTask(${task.id})">&times;</button>
        `;

        taskList.appendChild(li);
    });
}

// Function to toggle task completion status (PUT request)
async function toggleTask(id, completed) {
    try {
        await fetch(`${API_URL}/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ completed: completed })
        });
        fetchTasks();
    } catch (error) {
        console.error('Error updating task:', error);
    }
}

// Function to delete task (DELETE request)
async function deleteTask(id) {
    try {
        await fetch(`${API_URL}/${id}`, {
            method: 'DELETE'
        });
        fetchTasks();
    } catch (error) {
        console.error('Error deleting task:', error);
    }
}

// Helper utility function to prevent XSS (Cross Site Scripting) attacks
function escapeHtml(text) {
    const div = document.createElement('div');
    div.innerText = text;
    return div.innerHTML;
}
