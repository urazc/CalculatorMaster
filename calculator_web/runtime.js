'use strict';

// Small message bridge between the page and the Python worker.
class CalculatorRuntime {
  constructor() {
    this.nextId = 1;
    this.pending = new Map();
    this.failed = null;
    try {
      this.worker = new Worker('./python-worker.mjs', {type: 'module'});
      this.worker.addEventListener('message', (event) => {
        const message = event.data || {};
        const item = this.pending.get(message.id);
        if (!item) return;
        this.pending.delete(message.id);
        if (message.error) item.reject(new Error(message.error));
        else item.resolve(message.result);
      });
      this.worker.addEventListener('error', () => this.fail());
      this.worker.addEventListener('messageerror', () => this.fail());
    } catch (error) { this.fail(); }
  }
  fail() {
    this.failed = new Error('Could not load the calculator. Please check your internet connection and refresh the page.');
    this.pending.forEach((item) => item.reject(this.failed));
    this.pending.clear();
  }
  request(kind, data = {}) {
    if (this.failed) return Promise.reject(this.failed);
    return new Promise((resolve, reject) => {
      const id = this.nextId++;
      this.pending.set(id, {resolve, reject});
      this.worker.postMessage({id, kind, ...data});
    });
  }
  getOperations() { return this.request('catalog'); }
  calculate(operation, values) { return this.request('calculate', {operation, values}); }
}
window.calculatorRuntime = new CalculatorRuntime();
