import { useState } from 'react';
import axios from 'axios';
import { useNavigate } from 'react-router-dom';

export default function SubmitOrder() {
  const [username, setUsername] = useState('');
  const [color, setColor] = useState('Black');
  const [size, setSize] = useState('M');
  const [amount, setAmount] = useState(1);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const res = await axios.post('http://127.0.0.1:8000/submit', {
        username,
        color,
        size,
        amount: Number(amount),
      });
      const orderId = res.data;
      navigate(`/order/${orderId}`);
    } catch (err) {
      console.error(err);
      setError('Failed to submit order.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className='container'>
      <h1>Submit Hoodie Order</h1>
      {error && <p className='error'>{error}</p>}
      <form onSubmit={handleSubmit}>
        <label>Username</label>
        <input
          type='text'
          value={username}
          onChange={(e) => setUsername(e.target.value)}
          required
        />

        <label>Hoodie Color</label>
        <select value={color} onChange={(e) => setColor(e.target.value)}>
          <option>Black</option>
          <option>White</option>
        </select>

        <label>Size</label>
        <select value={size} onChange={(e) => setSize(e.target.value)}>
          <option>XS</option>
          <option>S</option>
          <option>M</option>
          <option>L</option>
          <option>XL</option>
        </select>

        <label>Amount</label>
        <input
          type='number'
          min='1'
          value={amount}
          onChange={(e) => setAmount(e.target.value)}
          required
        />

        <button type='submit'>
          {loading ? 'Submitting...' : 'Submit Order'}
        </button>
      </form>
    </div>
  );
}
