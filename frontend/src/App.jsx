import './App.css';
import Tasks from './components/Tasks.jsx';

function App() {
  return (
    <div>
      <header className="header">
        <h1>Task Manager</h1>
        <p>Управляй своими задачами</p>
      </header>

      <main className="main">
        <Tasks />
      </main>
    </div>
  );
}

export default App;