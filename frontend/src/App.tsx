import { useState, useEffect } from 'react';
import './App.css';

// --- Type Definitions ---
interface Finances {
  cash: number;
  income: number;
  expenses: number;
}

interface Job {
  id: number;
  title: string;
  salary: number;
}

interface Character {
  name: string;
  country: string;
  background: string;
  finances: Finances;
  job: Job | null;
}

// --- Components ---

// Job Board Component
function JobBoard({ setCharacter }: { setCharacter: (character: Character) => void }) {
  const [jobs, setJobs] = useState<Job[]>([]);

  useEffect(() => {
    const fetchJobs = async () => {
      const response = await fetch('http://localhost:8000/api/jobs');
      const data = await response.json();
      setJobs(data);
    };
    fetchJobs();
  }, []);

  const handleApply = async (jobId: number) => {
    const response = await fetch(`http://localhost:8000/api/character/apply-job?job_id=${jobId}`, {
      method: 'POST',
    });
    const updatedCharacter = await response.json();
    setCharacter(updatedCharacter);
  };

  return (
    <div>
      <h2>Job Market</h2>
      <div className="job-listings">
        {jobs.map((job) => (
          <div key={job.id} className="job-listing">
            <h3>{job.title}</h3>
            <p><strong>Salary:</strong> ${job.salary.toLocaleString()}/month</p>
            <button onClick={() => handleApply(job.id)}>Apply</button>
          </div>
        ))}
      </div>
    </div>
  );
}

// Character Dashboard Component
function CharacterDashboard({ character, setCharacter }: { character: Character, setCharacter: (character: Character | null) => void }) {
  return (
    <div>
      <h1>{character.name}'s Dashboard</h1>
      <div style={{ display: 'flex', justifyContent: 'space-around', marginBottom: '20px' }}>
        <div>
          <h2>Profile</h2>
          <p><strong>Country:</strong> {character.country}</p>
          <p><strong>Background:</strong> {character.background}</p>
          <p><strong>Current Job:</strong> {character.job ? character.job.title : 'Unemployed'}</p>
        </div>
        <div>
          <h2>Household Finances</h2>
          <p><strong>Cash:</strong> ${character.finances.cash.toLocaleString()}</p>
          <p><strong>Monthly Income:</strong> ${character.finances.income.toLocaleString()}</p>
          <p><strong>Monthly Expenses:</strong> ${character.finances.expenses.toLocaleString()}</p>
        </div>
      </div>
      <JobBoard setCharacter={setCharacter} />
      <button style={{marginTop: "20px"}} onClick={() => setCharacter(null)}>Create New Character</button>
    </div>
  );
}

// Main App Component
function App() {
  const [name, setName] = useState('');
  const [country, setCountry] = useState('USA');
  const [background, setBackground] = useState('');
  const [character, setCharacter] = useState<Character | null>(null);

  useEffect(() => {
    const fetchCharacter = async () => {
      try {
        const response = await fetch('http://localhost:8000/api/character');
        if (response.ok) {
          const data = await response.json();
          setCharacter(data);
        }
      } catch (error) {
        console.error("No existing character found or server not ready.");
      }
    };
    fetchCharacter();
  }, []);

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault();
    const response = await fetch('http://localhost:8000/api/character', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name, country, background, finances: { cash: 0, income: 0, expenses: 0 } }),
    });
    const data = await response.json();
    setCharacter(data);
  };

  if (character) {
    return <CharacterDashboard character={character} setCharacter={setCharacter} />;
  }

  return (
    <div className="App">
      <h1>Create Your Character</h1>
      <form onSubmit={handleSubmit}>
        <div>
          <label>Name:</label>
          <input type="text" value={name} onChange={(e) => setName(e.target.value)} required />
        </div>
        <div>
          <label>Starting Country:</label>
          <select value={country} onChange={(e) => setCountry(e.target.value)}>
            <option value="USA">USA</option>
            <option value="Canada">Canada</option>
            <option value="UK">UK</option>
            <option value="Australia">Australia</option>
          </select>
        </div>
        <div>
          <label>Background:</label>
          <textarea value={background} onChange={(e) => setBackground(e.target.value)} required />
        </div>
        <button type="submit">Create Character</button>
      </form>
    </div>
  );
}

export default App;