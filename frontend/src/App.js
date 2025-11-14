// src/App.js
import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './Navbar';
import Home from './Home';
import Dashboard from './Dashboard';
import Settings from './Settings';
import PagePtp from './PagePtp';
import PageSdw from './PageSdw';
import Notification from './Notification';
import { FormPtp } from './FormPtp'; // Import the Form component
import { FormSdw } from './FormSdw'; // Import the Form component
import './App.css';

function App() {
  return (
    <Router>
      <div>
        <Navbar />

        <hr />

        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/pagePtp" element={<PagePtp />} />
          <Route path="/pageSdw" element={<PageSdw />} />
          <Route path="/notification" element={<Notification />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/settings" element={<Settings />} />
          <Route path="/formPtp" element={<FormPtp />} />
          <Route path="/formSdw" element={<FormSdw />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
