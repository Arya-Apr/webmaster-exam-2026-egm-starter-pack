import React from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import SubmitOrder from './pages/SubmitOrder';
import ViewOrder from './pages/ViewOrder';

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path='/' element={<SubmitOrder />} />
        <Route path='/order/:id' element={<ViewOrder />} />
      </Routes>
    </BrowserRouter>
  );
}
