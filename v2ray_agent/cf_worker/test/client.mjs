// Speaks real VLESS-over-WebSocket to a worker and prints what came back.
//   node test/client.mjs ws://127.0.0.1:8787/ <uuid> [host] [port] [path]
const [wsUrl, uuid, host = 'registry.npmjs.org', port = '443', path = '/left-pad'] =
  process.argv.slice(2);

const hex = uuid.replace(/-/g, '');
const id = new Uint8Array(16);
for (let i = 0; i < 16; i++) id[i] = parseInt(hex.slice(i * 2, i * 2 + 2), 16);

const name = new TextEncoder().encode(host);
const header = new Uint8Array(1 + 16 + 1 + 1 + 2 + 1 + 1 + name.length);
let o = 0;
header[o++] = 0;                       // version
header.set(id, o); o += 16;            // uuid
header[o++] = 0;                       // addon length
header[o++] = 1;                       // command: TCP
header[o++] = (Number(port) >> 8) & 0xff;
header[o++] = Number(port) & 0xff;
header[o++] = 2;                       // address type: domain
header[o++] = name.length;
header.set(name, o);

const request = new TextEncoder().encode(
  `GET ${path} HTTP/1.1\r\nHost: ${host}\r\nUser-Agent: vless-test\r\nAccept: */*\r\nConnection: close\r\n\r\n`,
);

const ws = new WebSocket(wsUrl);
ws.binaryType = 'arraybuffer';
let received = 0;
let text = '';
const timer = setTimeout(() => { console.log('TIMEOUT'); process.exit(2); }, 20000);

ws.addEventListener('open', () => {
  ws.send(header);
  ws.send(request);
});
ws.addEventListener('message', (ev) => {
  const chunk = new Uint8Array(ev.data);
  received += chunk.length;
  text += new TextDecoder().decode(chunk);
  if (text.includes('\r\n\r\n') && received > 200) {
    const status = text.split('\r\n')[0];
    const spaced = text.indexOf('\r\n\r\n');
    console.log(`PASS ${status} | ${received} bytes through the tunnel`);
    clearTimeout(timer);
    ws.close();
    process.exit(0);
  }
});
ws.addEventListener('close', () => {
  clearTimeout(timer);
  if (received > 0) {
    console.log(`PARTIAL ${received} bytes: ${text.slice(0, 80)}`);
  } else {
    console.log('FAIL no data came back');
  }
  process.exit(received > 0 ? 0 : 1);
});
ws.addEventListener('error', (e) => {
  console.log('FAIL socket error', e.message || '');
  process.exit(1);
});
