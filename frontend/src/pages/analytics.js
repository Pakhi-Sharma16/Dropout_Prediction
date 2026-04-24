import Sidebar from "../components/Sidebar";
import { PieChart, Pie, Cell } from "recharts";

function Analytics() {

  const data = [
    { name: "High", value: 5 },
    { name: "Medium", value: 4 },
    { name: "Low", value: 6 }
  ];

  const colors = ["#ef4444", "#f59e0b", "#22c55e"];

  return (
    <div className="app">
      <Sidebar />

      <div className="content">
        <h2>Analytics</h2>

        <PieChart width={400} height={300}>
          <Pie data={data} dataKey="value" outerRadius={100}>
            {data.map((entry, i) => (
              <Cell key={i} fill={colors[i]} />
            ))}
          </Pie>
        </PieChart>
      </div>
    </div>
  );
}

export default Analytics;