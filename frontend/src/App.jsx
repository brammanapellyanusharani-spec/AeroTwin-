
import { Canvas } from "@react-three/fiber";
import { OrbitControls } from "@react-three/drei";
import "./App.css";

// 3D Aircraft Model
function Aircraft() {
  return (
    <group>
      {/* Main aircraft body */}
      <mesh rotation={[Math.PI / 2, 0, 0]}>
        <cylinderGeometry args={[0.22, 0.22, 4, 32]} />
        <meshStandardMaterial
          color="#dce7f5"
          metalness={0.5}
          roughness={0.3}
        />
      </mesh>

      {/* Aircraft nose */}
      <mesh
        position={[0, 0, -2.15]}
        rotation={[Math.PI / 2, 0, 0]}
      >
        <coneGeometry args={[0.22, 0.7, 32]} />
        <meshStandardMaterial color="#38bdf8" />
      </mesh>

      {/* Main wings */}
      <mesh>
        <boxGeometry args={[4.5, 0.12, 0.9]} />
        <meshStandardMaterial color="#64748b" />
      </mesh>

      {/* Rear wings */}
      <mesh position={[0, 0, 1.55]}>
        <boxGeometry args={[1.5, 0.1, 0.4]} />
        <meshStandardMaterial color="#38bdf8" />
      </mesh>

      {/* Vertical tail */}
      <mesh position={[0, 0.35, 1.6]}>
        <boxGeometry args={[0.12, 0.75, 0.5]} />
        <meshStandardMaterial color="#2563eb" />
      </mesh>
    </group>
  );
}

function App() {
  return (
    <div className="app">
      <header>
        <h1>AeroTwin</h1>
        <p>Aircraft Digital Twin Simulation</p>
      </header>

      <main>
        <section className="dashboard">

          {/* Information Panel */}
          <div className="info">
            <h2>Aircraft Visualization</h2>

            <p>Interactive 3D Aircraft Model</p>

            <p>
              Status: <span>Ready</span>
            </p>

            <p>Simulation: Initializing</p>

            <hr />

            <h3>Mouse Controls</h3>

            <p>Left Click + Drag: Rotate Aircraft</p>
            <p>Mouse Scroll: Zoom In / Zoom Out</p>
            <p>Right Click + Drag: Move Aircraft View</p>
            <p>Double Click: Reset Camera</p>

            <hr />

            <h3>3D Viewer</h3>
            <p>Mouse-controlled aircraft visualization.</p>
          </div>

          {/* 3D Viewer */}
          <div className="viewer">
            <Canvas
              camera={{
                position: [6, 4, 7],
                fov: 45
              }}
              onDoubleClick={(event) => {
                event.stopPropagation();
              }}
            >
              <color attach="background" args={["#101827"]} />

              <ambientLight intensity={1.5} />

              <directionalLight
                position={[5, 8, 5]}
                intensity={2}
              />

              <Aircraft />

              {/* Mouse Controls */}
              <OrbitControls
                makeDefault
                enableRotate={true}
                enableZoom={true}
                enablePan={true}
                rotateSpeed={1}
                zoomSpeed={1}
                panSpeed={1}
                minDistance={3}
                maxDistance={20}
                target={[0, 0, 0]}
              />

              <gridHelper args={[12, 12]} />
            </Canvas>
          </div>

        </section>
      </main>
    </div>
  );
}

export default App;
