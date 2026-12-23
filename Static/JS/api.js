const BASE_URL = "";
export async function getJSON(path) {
const response = await fetch(BASE_URL + path);
if (!response.ok) {
// fetch does NOT fail on 404 or 500 by itself — we must check
throw new Error(`Request failed: ${response.status} ${path}`);
}
return response.json();
}