// vless.js — pure helpers for the VLESS-over-WebSocket relay.
//
// The wire format (client → server) is:
//
//   1 byte   version (0, ignored)
//   16 bytes user id (UUID, big-endian)
//   1 byte   addons length  (n)
//   n bytes  addons
//   1 byte   command (1 = TCP)
//   2 bytes  port (big-endian)
//   1 byte   address type   (1 = IPv4, 2 = domain, 3 = IPv6)
//   ...      address bytes (domain: 1 length byte + name)
//
// Everything after that is the TLS/plain payload; the server only needs to
// open a TCP connection to (address, port) and pipe both directions.

export const ADDR = { IPV4: 1, DOMAIN: 2, IPV6: 3 };
export const CMD = { TCP: 1, UDP: 2 };

const UUID_RE =
  /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

export function isValidUuid(value) {
  return typeof value === "string" && UUID_RE.test(value.trim());
}

/** UUID string -> 16 raw bytes. */
export function uuidToBytes(uuid) {
  const hex = String(uuid).replace(/-/g, "").trim();
  if (!isValidUuid(uuid)) throw new Error(`invalid uuid: ${uuid}`);
  const out = new Uint8Array(16);
  for (let i = 0; i < 16; i++) {
    out[i] = parseInt(hex.substr(i * 2, 2), 16);
  }
  return out;
}

export function bytesToUuid(bytes) {
  const hex = [...bytes].map((b) => b.toString(16).padStart(2, "0")).join("");
  return [
    hex.slice(0, 8),
    hex.slice(8, 12),
    hex.slice(12, 16),
    hex.slice(16, 20),
    hex.slice(20, 32),
  ].join("-");
}

export function uuidEquals(a, b) {
  try {
    return bytesToUuid(uuidToBytes(a)) === bytesToUuid(uuidToBytes(b));
  } catch {
    return false;
  }
}

/**
 * Parse a VLESS request header.
 * Returns { ok, version, uuid, command, port, addressType, address,
 *           headerLength, payload } — "payload" is the already buffered
 *           application data that arrived together with the header.
 */
export function parseVlessRequest(buffer) {
  const bytes = buffer instanceof Uint8Array ? buffer : new Uint8Array(buffer);
  if (bytes.length < 18 + 1 + 2 + 1) {
    return { ok: false, error: "short-header" };
  }
  const view = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  const version = bytes[0];
  const uuid = bytesToUuid(bytes.subarray(1, 17));
  const addonsLength = bytes[17];
  if (addonsLength > 64) return { ok: false, error: "addons-too-long" };

  let offset = 18 + addonsLength;
  if (bytes.length < offset + 4) return { ok: false, error: "short-header" };
  const command = bytes[offset];
  const port = view.getUint16(offset + 1);
  const addressType = bytes[offset + 3];
  offset += 4;

  let address = "";
  if (addressType === ADDR.IPV4) {
    if (bytes.length < offset + 4) return { ok: false, error: "short-address" };
    address = `${bytes[offset]}.${bytes[offset + 1]}.${bytes[offset + 2]}.${
      bytes[offset + 3]
    }`;
    offset += 4;
  } else if (addressType === ADDR.DOMAIN) {
    if (bytes.length < offset + 1) return { ok: false, error: "short-address" };
    const length = bytes[offset];
    offset += 1;
    if (bytes.length < offset + length) {
      return { ok: false, error: "short-address" };
    }
    address = new TextDecoder().decode(bytes.subarray(offset, offset + length));
    offset += length;
  } else if (addressType === ADDR.IPV6) {
    if (bytes.length < offset + 16) return { ok: false, error: "short-address" };
    const parts = [];
    for (let i = 0; i < 16; i += 2) {
      parts.push(
        ((bytes[offset + i] << 8) | bytes[offset + i + 1]).toString(16),
      );
    }
    address = parts.join(":");
    offset += 16;
  } else {
    return { ok: false, error: `bad-address-type:${addressType}` };
  }

  if (!address || !port) return { ok: false, error: "incomplete-target" };
  return {
    ok: true,
    version,
    uuid,
    command,
    port,
    addressType,
    address,
    headerLength: offset,
    payload: bytes.subarray(offset),
  };
}

/** Build the 2-byte VLESS response header (version + addons length). */
export function vlessResponseHeader() {
  return new Uint8Array([0, 0]);
}

/**
 * Build a share link for this worker.
 * The "clean IP" trick: connect to a Cloudflare anycast address (or the
 * worker's own hostname) while presenting the worker hostname as SNI/Host.
 */
export function buildVlessLink({
  host,
  uuid,
  path = "/",
  address = "",
  port = 443,
  name = "FreeVPN edge",
  sni = "",
}) {
  const server = address || host;
  const params = new URLSearchParams({
    encryption: "none",
    security: "tls",
    sni: sni || host,
    fp: "chrome",
    type: "ws",
    host,
    path,
    alpn: "http/1.1",
  });
  return `vless://${uuid}@${server}:${port}?${params.toString()}#${
    encodeURIComponent(name)
  }`;
}

/** UTF-8 safe base64 (btoa alone breaks on Persian names). */
export function base64Utf8(text) {
  const bytes = new TextEncoder().encode(text);
  let binary = "";
  for (const byte of bytes) binary += String.fromCharCode(byte);
  return btoa(binary);
}

/** Split a comma separated env list into trimmed, non-empty items. */
export function listFrom(value) {
  return String(value || "")
    .split(/[\s,]+/)
    .map((item) => item.trim())
    .filter(Boolean);
}
