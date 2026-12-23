export function setState(panelId, state) {
  document.getElementById(panelId).dataset.state = state;
}

// loader: a function that fetches data
// render: a function that draws it
export async function loadPanel(panelId, loader, render) {
  setState(panelId, "loading");
  try {
    const data = await loader();
    if (Array.isArray(data) && data.length === 0) {
      setState(panelId, "empty");
      return;
    }
    setState(panelId, "ready"); // show the panel BEFORE drawing:
    render(data); // Chart.js can't measure a hidden canvas
  } catch (err) {
    console.error(err);
    setState(panelId, "error");
  }
}

export function formatPct(value) {
  return value === null || value === undefined ? "—" : 
  `${Math.round(value)}%`;
}