import http from 'k6/http';
import { sleep } from 'k6';
export default function () {
  http.post('http://localhost:8080/api/v1/data/shorten', JSON.stringify({url:'https://example.com'}), {headers:{'Content-Type':'application/json'}});
  sleep(1);
}
