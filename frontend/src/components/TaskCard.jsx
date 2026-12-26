import { useState } from "react";
import "./TaskCard.css";

const TaskCard = ({ id, title, completed, onToggle, onEdit, onDelete }) => {
    const [isEditing, setIsEditing] = useState(false);
    const [newTitle, setNewTitle] = useState(title);

    const saveTask = () => {
        if (newTitle.trim() === "") {
            return;
        }

        onEdit(id, newTitle);
        setIsEditing(false);
    };

    return (
        <article className="task-card">
            {isEditing ? (
                <input
                    type="text"
                    value={newTitle}
                    onChange={event => setNewTitle(event.target.value)}
                />
            ) : (
                <span>{title}</span>
            )}

            <span>
                {completed ? "Выполнено" : "В процессе"}
            </span>

            <button onClick={() => onToggle(id, completed)}>
                {completed ? "Вернуть" : "Выполнить"}
            </button>

            {isEditing ? (
                <>
                    <button onClick={saveTask}>Сохранить</button>
                    <button onClick={() => {
                        setNewTitle(title);
                        setIsEditing(false);
                    }}>
                        Отмена
                    </button>
                </>
            ) : (
                <button onClick={() => setIsEditing(true)}>
                    Редактировать
                </button>
            )}

            <button onClick={() => onDelete(id)}>
                Удалить
            </button>
        </article>
    );
};

export default TaskCard;
