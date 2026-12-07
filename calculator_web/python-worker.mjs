// The real student Python modules run in a worker, so calculations do not
// block the page. The runtime is loaded in the visitor's browser.
import { loadPyodide } from 'https://cdn.jsdelivr.net/pyodide/v0.27.7/full/pyodide.mjs';

async function loadFile(url) {
  const response = await fetch(url);
  if (!response.ok) throw new Error(`Could not load ${url}.`);
  return response;
}

async function initialise() {
  const [pyodide, archiveResponse, engineResponse] = await Promise.all([
    loadPyodide({indexURL: 'https://cdn.jsdelivr.net/pyodide/v0.27.7/full/'}),
    loadFile('./operations.zip'),
    loadFile('./browser_engine.py')
  ]);
  const archiveBytes = new Uint8Array(await archiveResponse.arrayBuffer());
  const engineCode = await engineResponse.text();
  pyodide.FS.mkdir('/calculator');
  pyodide.FS.writeFile('/calculator/operations.zip', archiveBytes);
  pyodide.FS.writeFile('/calculator/browser_engine.py', engineCode);
  pyodide.runPython(`
import sys, zipfile, json
sys.path.insert(0, '/calculator')
with zipfile.ZipFile('/calculator/operations.zip') as archive:
    archive.extractall('/calculator')
import browser_engine
`);
  return pyodide;
}

const ready = initialise();
self.onmessage = async (event) => {
  const {id, kind, operation, values} = event.data || {};
  try {
    const pyodide = await ready;
    if (kind === 'catalog') {
      const text = pyodide.runPython('json.dumps(browser_engine.public_catalog())');
      self.postMessage({id, result: JSON.parse(text)});
      return;
    }
    if (kind === 'calculate') {
      pyodide.globals.set('_calculator_request', JSON.stringify({operation, values}));
      const text = pyodide.runPython('browser_engine.run_request(_calculator_request)');
      const response = JSON.parse(text);
      self.postMessage({id, ...response});
      return;
    }
    self.postMessage({id, error: 'Unknown calculator request.'});
  } catch (error) {
    self.postMessage({id, error: 'Could not load the calculator. Please check your internet connection and refresh the page.'});
  }
};
