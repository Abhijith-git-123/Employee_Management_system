function authHeaders() {
  const access = localStorage.getItem('access');
  const headers = {'Content-Type':'application/json'};
  if (access) headers['Authorization'] = 'Bearer ' + access;
  return headers;
}

// convenience fetch wrapper
async function apiFetch(url, opts = {}) {
  opts.headers = Object.assign({}, opts.headers || {}, authHeaders());
  const res = await fetch(url, opts);
  const body = await res.json().catch(() => ({}));
  return { ok: res.ok, status: res.status, body };
}
