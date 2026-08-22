import './App.css'
import Topology from './Topology'

function App() {
  return (
    <div className="dashboard">

      <header className="header">
        <div>
          <h1>STREAMFORGE</h1>
          <p>Distributed Stream Monitor</p>
        </div>

        <div className="system-status">
          <span className="status-dot"></span>
          SYSTEM LIVE
        </div>
      </header>


      <section className="stats">

        <div className="stat-card">
          <h3>WORKERS</h3>
          <strong>3</strong>
          <p>Active workers</p>
        </div>

        <div className="stat-card">
          <h3>EVENTS / SEC</h3>
          <strong>1,250</strong>
          <p>Processing throughput</p>
        </div>

        <div className="stat-card">
          <h3>KAFKA LAG</h3>
          <strong>12</strong>
          <p>Messages behind</p>
        </div>

      </section>


      <section className="topology-section">

        <h2>STREAM TOPOLOGY</h2>

        <div className="topology">
  <Topology />
</div>

      </section>

    </div>
  )
}

export default App