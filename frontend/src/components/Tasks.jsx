import { useState, useEffect } from "react";
import TaskCard from "./TaskCard.jsx";
import "./Tasks.css";

const API_URL = "http://127.0.0.1:8000/tasks";

const Tasks = () => {
    const [tasks, setTasks] = useState([]);
    const [title, setTitle] = useState("");

    useEffect(() => {
        fetch(API_URL)
            .then(response => response.json())
            .then(data => setTasks(data));
    }, []);


    const createTask = () => {
        if (title.trim() === "") {
            return;
        }

        fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ title: title })
        })
            .then(response => response.json())
            .then(data => {
                setTasks([...tasks, data]);
                setTitle("");
            });
    };


    const toggleTask = (id, completed) => {
        fetch(`${API_URL}/${id}`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ completed: !completed })
        })
            .then(response => response.json())
            .then(updatedTask => {
                setTasks(tasks.map(task =>
                    task.id === id ? updatedTask : task
                ));
            })
    };


    const editTask = (id, title) => {
        fetch(`${API_URL}/${id}`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ title: title })
        })
            .then(response => response.json())
            .then(updatedTask => {
                setTasks(tasks.map(task =>
                    task.id === id ? updatedTask : task
                ));
            });
    };


    const deleteTask = (id) => {
        fetch(`${API_URL}/${id}`, {
            method: "DELETE"
        })
            .then(() => {
                setTasks(tasks.filter(task => task.id !== id));
            });
    };

    
    return (
        <section>
            <div className="task-form">
                <input
                    type="text"
                    placeholder="Название задачи"
                    value={title}
                    onChange={event => setTitle(event.target.value)}
                />

                <button onClick={createTask}>
                    Добавить
                </button>
            </div>

            <div className="task-list">
                {tasks.map(task => (
                    <TaskCard
                        key={task.id}
                        id={task.id}
                        title={task.title}
                        completed={task.completed}
                        onToggle={toggleTask}
                        onEdit={editTask}
                        onDelete={deleteTask}
                    />
                ))}
            </div>
        </section>
    );
};

export default Tasks;