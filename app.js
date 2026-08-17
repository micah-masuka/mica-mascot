async function startMica() {
  const status = document.querySelector('#pet-status');

  try {
    const pyodide = await loadPyodide();
    const python = await fetch('main.py').then((response) => {
      if (!response.ok) throw new Error(`Could not load Python (${response.status})`);
      return response.text();
    });
    await pyodide.runPythonAsync(python);
  } catch (error) {
    console.error(error);
    status.textContent = 'Mica could not wake up. Please refresh and try again.';
  }
}

window.addEventListener('DOMContentLoaded', startMica);
