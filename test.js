import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  vus: 10,            // 并发用户数：先从 10 开始
  duration: '30s',    // 持续 30 秒
};

export default function () {
  const url = 'https://nonspinose-rayne-exordial.ngrok-free.dev/';
  const res = http.get(url);

  check(res, {
    'status is 200/302': (r) => r.status === 200 || r.status === 302,
  });

  sleep(1);
}
