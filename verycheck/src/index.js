import React from 'react';
import ReactDOM from 'react-dom/client';
import './index.css'; // <-- THIS LINE LOADS ALL YOUR STYLES
import App from './App';
import reportWebVitals from './reportWebVitals';

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);

reportWebVitals();