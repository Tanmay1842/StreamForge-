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
      <section className="worker-section">

  <h2>WORKER STATUS</h2>

  <div className="worker-table">

    <div className="worker-row worker-header">
      <span>WORKER</span>
      <span>STATUS</span>
      <span>EVENTS / SEC</span>
      <span>PARTITION</span>
    </div>

    <div className="worker-row">
      <span>Worker 1</span>
      <span className="healthy">● Healthy</span>
      <span>420</span>
      <span>0 - 3</span>
    </div>

    <div className="worker-row">
      <span>Worker 2</span>
      <span className="healthy">● Healthy</span>
      <span>410</span>
      <span>4 - 7</span>
    </div>

    <div className="worker-row">
      <span>Worker 3</span>
      <span className="healthy">● Healthy</span>
      <span>420</span>
      <span>8 - 11</span>
    </div>

  </div>

</section>

    </div>
  )
}

export default App