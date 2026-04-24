import { useState } from "react";
import Sidebar from "../components/Sidebar";
import { motion } from "framer-motion";

function Students() {

  const [selected, setSelected] = useState(null);

  const students = [
    { name: "Riya", risk: 80 },
    { name: "Arjun", risk: 45 },
    { name: "Meera", risk: 20 }
  ];

  return (
    <div className="app">
      <Sidebar />

      <div className="content" style={{ display: "flex", gap: "20px" }}>

        <div style={{ flex: 2 }}>
          <h2>Students</h2>

          <table>
            <tbody>
              {students.map((s, i) => (
                <tr key={i} onClick={() => setSelected(s)}>
                  <td>{s.name}</td>
                  <td>{s.risk}%</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <motion.div
          className="panel"
          style={{ flex: 1 }}
          initial={{ x: 100, opacity: 0 }}
          animate={{ x: 0, opacity: 1 }}
        >
          <h3>Details</h3>

          {!selected ? <p>Select student</p> : (
            <>
              <h4>{selected.name}</h4>
              <p>Risk: {selected.risk}%</p>
            </>
          )}
        </motion.div>

      </div>
    </div>
  );
}

export default Students;