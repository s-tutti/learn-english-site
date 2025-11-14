// src/Notification.js
import React, { useEffect } from 'react';
import io from 'socket.io-client';

const Notification = () => {
  useEffect(() => {
    const socket = io('ws://localhost:8765');

    // Listen for messages from the backend
    socket.on('message', (data) => {
      console.log('Received message from backend:', data);

      // You can update your state or perform any action in response to the backend message
    });

    return () => {
      // Disconnect the socket when the component unmounts
      socket.disconnect();
    };
  }, []); // Empty dependency array means this effect runs once on mount

  return <h2>Notifications</h2>;
};

export default Notification;
