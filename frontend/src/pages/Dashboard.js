import Sidebar from "../components/Sidebar";
import { motion } from "framer-motion";

function Dashboard() {
  return (
    <div className="app">
      <Sidebar />

      <div className="content">
        <h2>Dashboard</h2>

        <div className="cards">
          {["High Risk", "Medium Risk", "Low Risk"].map((t, i) => (
            <motion.div
              key={i}
              className={`card ${i===0?"red":i===1?"orange":"green"}`}
              whileHover={{ scale: 1.05 }}
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
            >
              {t}: {Math.floor(Math.random()*10)}
            </motion.div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default Dashboard;