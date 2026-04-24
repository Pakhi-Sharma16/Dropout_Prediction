import { useState } from "react";
import Sidebar from "../components/Sidebar";

function Upload() {

  const [data, setData] = useState([]);

  const handleUpload = async (e) => {
    const file = e.target.files[0];
    const formData = new FormData();
    formData.append("file", file);

    const res = await fetch("http://localhost:8000/api/upload/", {
      method: "POST",
      body: formData
    });

    const result = await res.json();
    setData(result);
  };

  return (
    <div className="app">
      <Sidebar />

      <div className="content">
        <h2>Upload Data</h2>

        <input type="file" onChange={handleUpload} />

        <table>
          <tbody>
            {data.map((d, i) => (
              <tr key={i}>
                <td>{d.name}</td>
                <td>{d.risk}%</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default Upload;