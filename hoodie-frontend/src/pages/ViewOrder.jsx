import { useState, useEffect } from 'react';
import axios from 'axios';
import { useParams } from 'react-router-dom';

export default function ViewOrder() {
  const { id } = useParams();
  const [order, setOrder] = useState(null);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchOrder = async () => {
      try {
        const res = await axios.get(
          `http://127.0.0.1:8000/order?order_id=${id}`,
        );
        if (res.data) setOrder(res.data);
        else setError('Order not found.');
      } catch (err) {
        console.error(err);
        setError('Failed to fetch order.');
      }
    };
    fetchOrder();
  }, [id]);

  if (error) return <div className='container error'>{error}</div>;
  if (!order) return <div className='container'>Loading...</div>;

  return (
    <div className='container'>
      <h1>Order Details</h1>
      <p>
        <strong>Username:</strong> {order.username}
      </p>
      <p>
        <strong>Color:</strong> {order.color}
      </p>
      <p>
        <strong>Size:</strong> {order.size}
      </p>
      <p>
        <strong>Amount:</strong> {order.amount}
      </p>
    </div>
  );
}
