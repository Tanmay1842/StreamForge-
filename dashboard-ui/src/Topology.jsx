import { useCallback } from 'react'
import {
  ReactFlow,
  MiniMap,
  Controls,
  Background,
  addEdge,
  useNodesState,
  useEdgesState,
} from '@xyflow/react'

import '@xyflow/react/dist/style.css'

const initialNodes = [
  {
    id: 'kafka',
    position: { x: 350, y: 50 },
    data: {
      label: (
        <div className="custom-node kafka-node">
          <strong>KAFKA</strong>
          <span>Message Broker</span>
        </div>
      ),
    },
  },

  {
    id: 'worker1',
    position: { x: 50, y: 250 },
    data: {
      label: (
        <div className="custom-node worker-node">
          <strong>WORKER 1</strong>
          <span>🟢 Healthy</span>
        </div>
      ),
    },
  },

  {
    id: 'worker2',
    position: { x: 300, y: 250 },
    data: {
      label: (
        <div className="custom-node worker-node">
          <strong>WORKER 2</strong>
          <span>🟢 Healthy</span>
        </div>
      ),
    },
  },

  {
    id: 'worker3',
    position: { x: 550, y: 250 },
    data: {
      label: (
        <div className="custom-node worker-node">
          <strong>WORKER 3</strong>
          <span>🟢 Healthy</span>
        </div>
      ),
    },
  },

  {
    id: 'rocksdb',
    position: { x: 350, y: 450 },
    data: {
      label: (
        <div className="custom-node rocksdb-node">
          <strong>ROCKSDB</strong>
          <span>State Store</span>
        </div>
      ),
    },
  },
]

const initialEdges = [
  {
    id: 'kafka-worker1',
    source: 'kafka',
    target: 'worker1',
  },
  {
    id: 'kafka-worker2',
    source: 'kafka',
    target: 'worker2',
  },
  {
    id: 'kafka-worker3',
    source: 'kafka',
    target: 'worker3',
  },
  {
    id: 'worker1-rocksdb',
    source: 'worker1',
    target: 'rocksdb',
  },
  {
    id: 'worker2-rocksdb',
    source: 'worker2',
    target: 'rocksdb',
  },
  {
    id: 'worker3-rocksdb',
    source: 'worker3',
    target: 'rocksdb',
  },
]

function Topology() {
  const [nodes, setNodes, onNodesChange] =
    useNodesState(initialNodes)

  const [edges, setEdges, onEdgesChange] =
    useEdgesState(initialEdges)

  const onConnect = useCallback(
    (connection) =>
      setEdges((edges) => addEdge(connection, edges)),
    [setEdges]
  )

  return (
    <div className="topology-container">
      <ReactFlow
        nodes={nodes}
        edges={edges}
        onNodesChange={onNodesChange}
        onEdgesChange={onEdgesChange}
        onConnect={onConnect}
      >
        <MiniMap />
        <Controls />
        <Background />
      </ReactFlow>
    </div>
  )
}

export default Topology