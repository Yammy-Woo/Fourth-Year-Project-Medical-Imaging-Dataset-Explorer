import { React, useState } from 'react';
import ReactDOM from 'react-dom/client';
import { BrowserRouter, Routes, Route } from "react-router-dom";
import './index.css';
import Collections from './components/collections';
import Patients from './components/patients';
import Collection from './components/collection';
import Series from './components/series';
import reportWebVitals from './reportWebVitals';

export default function App() {
  return (
    <div id="App">
      <div id="Content">
        <BrowserRouter>
          <Routes>
            <Route index element={<Collections />}></Route>
            <Route path="/collections" element={<Collections />}></Route>
            <Route path="/:collection/patients" element={<Patients />}></Route>
            <Route path="/:collection/series" element={<Collection />}></Route>
            <Route path="/series/:seriesUid" element={<Series />}></Route>
          </Routes>
        </BrowserRouter>
      </div>
    </div>
  );
}

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<App />);

// If you want to start measuring performance in your app, pass a function
// to log results (for example: reportWebVitals(console.log))
// or send to an analytics endpoint. Learn more: https://bit.ly/CRA-vitals
reportWebVitals();
