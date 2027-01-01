// tests.mjs — node --test style tests for the relay helpers.
// Run: node freevpn/relay/tests.mjs
import assert from "node:assert/strict";
import {
  ADDR,
  CMD,
  base64Utf8,
  buildVlessLink,
  bytesToUuid,
  isValidUuid,
  listFrom,
  parseVlessRequest,
  uuidEquals,
  uuidToBytes,
  vlessResponseHeader,
} from "./vless.js";

const UUID = "4c1f4f0e-2b8f-4b0e-9d3e-1a2b3c4d5e6f";
let passed = 0;
function test(name, fn) {
  try {
    fn();
    passed++;
    console.log(`  ✓ ${name}`);
  } catch (error) {
    console.error(`  ✗ ${name}\n    ${error.message}`);
    process.exitCode = 1;
  }
}

// ---------------------------------------------------------------- uuid
test("uuid validation", () => {
  assert.equal(isValidUuid(UUID), true);
  assert.equal(isValidUuid("nope"), false);
  assert.equal(isValidUuid(""), false);
  assert.equal(isValidUuid(UUID.toUpperCase()), true);
});

test("uuid round trip", () => {
  const bytes = uuidToBytes(UUID);
  assert.equal(bytes.length, 16);
  assert.equal(bytesToUuid(bytes), UUID);
  assert.equal(uuidEquals(UUID, UUID.toUpperCase()), true);
  assert.equal(uuidEquals(UUID, "00000000-0000-0000-0000-000000000000"), false);
});

// ------------------------------------------------------- vless header
function buildRequest({ uuid = UUID, host = "example.com", port = 443 } = {}) {
  const hostBytes = new TextEncoder().encode(host);
  const head = new Uint8Array(1 + 16 + 1 + 1 + 2 + 1 + 1 + hostBytes.length);
  let i = 0;
  head[i++] = 0; // version
  head.set(uuidToBytes(uuid), i);
  i += 16;
  head[i++] = 0; // no addons
  head[i++] = CMD.TCP;
  head[i++] = (port >> 8) & 0xff;
  head[i++] = port & 0xff;
  head[i++] = ADDR.DOMAIN;
  head[i++] = hostBytes.length;
  head.set(hostBytes, i);
  return head;
}

test("parse domain request", () => {
  const header = buildRequest({ host: "www.google.com", port: 443 });
  const parsed = parseVlessRequest(header);
  assert.equal(parsed.ok, true);
  assert.equal(parsed.uuid, UUID);
  assert.equal(parsed.command, CMD.TCP);
  assert.equal(parsed.port, 443);
  assert.equal(parsed.address, "www.google.com");
  assert.equal(parsed.headerLength, header.length);
  assert.equal(parsed.payload.length, 0);
});

test("parse request with payload", () => {
  const header = buildRequest();
  const payload = new TextEncoder().encode("GET / HTTP/1.1\r\n\r\n");
  const buffer = new Uint8Array(header.length + payload.length);
  buffer.set(header, 0);
  buffer.set(payload, header.length);
  const parsed = parseVlessRequest(buffer);
  assert.equal(parsed.ok, true);
  assert.equal(new TextDecoder().decode(parsed.payload), "GET / HTTP/1.1\r\n\r\n");
});

test("parse ipv4 request", () => {
  const ip = [1, 2, 3, 4];
  const head = new Uint8Array(1 + 16 + 1 + 1 + 2 + 1 + 4);
  head[0] = 0;
  head.set(uuidToBytes(UUID), 1);
  head[17] = 0; // addons length
  head[18] = CMD.TCP;
  head[19] = 0;
  head[20] = 80; // port 80
  head[21] = ADDR.IPV4;
  head.set(ip, 22);
  const parsed = parseVlessRequest(head);
  assert.equal(parsed.ok, true);
  assert.equal(parsed.address, "1.2.3.4");
  assert.equal(parsed.port, 80);
  assert.equal(parsed.addressType, ADDR.IPV4);
});

test("parse ipv6 request", () => {
  const head = new Uint8Array(1 + 16 + 1 + 1 + 2 + 1 + 16);
  head[0] = 0;
  head.set(uuidToBytes(UUID), 1);
  head[18] = CMD.TCP;
  head[19] = 0x01;
  head[20] = 0xbb; // port 443
  head[21] = ADDR.IPV6;
  head[22 + 15] = 1; // ::1
  const parsed = parseVlessRequest(head);
  assert.equal(parsed.ok, true);
  assert.equal(parsed.port, 443);
  assert.equal(parsed.address.endsWith(":1"), true);
});

test("short header is rejected without throwing", () => {
  const parsed = parseVlessRequest(new Uint8Array([0, 1, 2]));
  assert.equal(parsed.ok, false);
  assert.equal(parsed.error, "short-header");
});

test("bad address type is reported", () => {
  const head = buildRequest();
  const copy = new Uint8Array(head);
  copy[head.length - 2 - "example.com".length] = 9; // garbage address type
  const parsed = parseVlessRequest(copy);
  assert.equal(parsed.ok, false);
  assert.match(parsed.error, /bad-address-type/);
});

test("response header", () => {
  assert.deepEqual([...vlessResponseHeader()], [0, 0]);
});

// ------------------------------------------------------------- links
test("share link has tls + ws + host", () => {
  const link = buildVlessLink({
    host: "demo.workers.dev",
    uuid: UUID,
    path: "/ws",
    name: "test",
  });
  assert.match(link, /^vless:\/\/4c1f4f0e/);
  assert.match(link, /security=tls/);
  assert.match(link, /type=ws/);
  assert.match(link, /host=demo\.workers\.dev/);
  assert.match(link, /path=%2Fws/);
  assert.match(link, /#test/);
});

test("clean ip variant keeps the worker hostname as sni", () => {
  const link = buildVlessLink({
    host: "demo.workers.dev",
    uuid: UUID,
    address: "104.16.0.0",
    name: "clean",
  });
  assert.match(link, /@104\.16\.0\.0:443/);
  assert.match(link, /sni=demo\.workers\.dev/);
  assert.match(link, /host=demo\.workers\.dev/);
});

test("persian names survive base64", () => {
  const blob = base64Utf8("سلام freevpn");
  const decoded = Buffer.from(blob, "base64").toString("utf8");
  assert.equal(decoded, "سلام freevpn");
});

test("env list parsing", () => {
  assert.deepEqual(listFrom("a, b ,,c\n"), ["a", "b", "c"]);
  assert.deepEqual(listFrom(""), []);
});

console.log(`\n${passed} test(s) passed`);
if (process.exitCode) process.exit(process.exitCode);
