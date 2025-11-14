// src/Home.js
import React, { useState, useEffect } from 'react';

const Home = () => {
  const [executionData, setExecutionData] = useState([]);

  useEffect(() => {
    const fetchData = async () => {
      try {
        // Fetch data from the backend using fetch
        const response = await fetch("http://localhost:8765/get_execution_data");
        console.log('----- 100')
        console.log(response)
        const data = await response.json();
        setExecutionData(data);
        console.log('----- 200')
        console.log(data)

        // Convert the array of strings to an array of objects
        const formattedData = data.map((item) => ({
          exec_id: item[0],
          exec_kind: item[1],
          exec_status: item[2],
          text_title: item[3],
          text_whole: item[4],
          text2speech_generator: item[5],
          speaker_ja: item[6],
          speaker_en: item[7],
          download: item[8],
          create_datetime: item[9],
          update_datetime: item[10]
        }));

        setExecutionData(formattedData);

      } catch (error) {
        console.error("Error fetching data:", error);
      }
    };

    // Call the fetchData function when the component mounts
    fetchData();
  }, []); // Empty dependency array ensures this effect runs once when the component mounts

  const downloadFile = async (execId, fileName) => {
    try {
      const response = await fetch(`http://localhost:8765/download/${execId}`);
      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = fileName;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
    } catch (error) {
      console.error("Error downloading file:", error);
    }
  };

  return (
    <div>
      <h2>Execution Data</h2>
      <table>
        <thead>
          <tr>
            <th>Created At</th>
            <th>Kind</th>
            <th>Status</th>
            <th>Title</th>
            <th>Text</th>
            <th>Generator</th>
            <th>Speaker (JA)</th>
            <th>Speaker (EN)</th>
            <th>Download</th>
          </tr>
        </thead>
        <tbody>
        {executionData.map((execution, index) => (
            // Add a unique key for each row
            <tr key={index}>
              <td>{execution.create_datetime}</td>
              <td>{execution.exec_kind}</td>
              <td>{execution.exec_status}</td>
              <td>{execution.text_title}</td>
              <td>{execution.text_whole}</td>
              <td>{execution.text2speech_generator}</td>
              <td>{execution.speaker_ja}</td>
              <td>{execution.speaker_en}</td>
              <td>
              <button onClick={() => downloadFile(execution.exec_id, `${execution.exec_id}.mp3`)}>Download</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default Home;
