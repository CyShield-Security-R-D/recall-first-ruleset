import axios from 'axios';
import { useEffect, useState } from 'react';

const weatherClient = axios.create({ timeout: 4000 });

export function ForecastPanel({ city }: { city: string }) {
  const [forecast, setForecast] = useState<string>('');
  const [alerts, setAlerts] = useState<string[]>([]);

  useEffect(() => {
    // ruleid: vygl.typescript.react.insecure-http-request
    fetch('http://api.weather.example.net/v2/forecast', { method: 'GET' })
      .then((reply) => reply.text())
      .then(setForecast);
    // ruleid: vygl.typescript.react.insecure-http-request
    axios.get('http://alerts.weather.example.net/active').then((reply) => setAlerts(reply.data));
  }, [city]);

  const subscribe = async () => {
    // ruleid: vygl.typescript.react.insecure-http-request
    await weatherClient.post('http://push.weather.example.net/subscribe', { city });
    // ruleid: vygl.typescript.react.insecure-http-request
    await axios({ method: 'put', url: 'http://prefs.weather.example.net/me', data: { city } });
  };

  const refresh = async () => {
    // ok: vygl.typescript.react.insecure-http-request
    const reply = await fetch('https://api.weather.example.net/v2/forecast');
    // ok: vygl.typescript.react.insecure-http-request
    const local = await axios.get('http://localhost:8787/mock/alerts');
    // ok: vygl.typescript.react.insecure-http-request
    await weatherClient.post('https://push.weather.example.net/subscribe', { city });
    // ok: vygl.typescript.react.insecure-http-request
    const cached = sessionCache.get('http://api.weather.example.net/v2/forecast');
    setForecast(cached ?? (await reply.text()));
    setAlerts(local.data);
  };

  return (
    <section>
      <h2>{city}</h2>
      <p>{forecast}</p>
      <ul>{alerts.map((item) => <li key={item}>{item}</li>)}</ul>
      <button onClick={subscribe}>Subscribe</button>
      <button onClick={refresh}>Refresh</button>
    </section>
  );
}
