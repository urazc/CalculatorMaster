'use strict';

const $ = (id) => document.getElementById(id);
const displayEl = $('display');
const expressionEl = $('expression');
const calculatorError = $('calculator-error');
const historyList = $('history-list');
const operationSelect = $('operation-select');
const operationFields = $('operation-fields');
const functionError = $('function-error');
const functionResult = $('function-result-value');
const groupTabs = $('group-tabs');

const symbols = {add: '+', subtract: '−', multiply: '×', divide: '÷'};
let displayValue = '0';
let firstValue = null;
let firstShown = '';
let pendingOperation = null;
let waitingForNumber = false;
let justCalculated = false;
let operations = [];
let activeGroup = 'Basics';
let history = [];
let keyQueue = Promise.resolve();
let engineReady = false;

function setDisplay(raw, shown = raw) {
  displayValue = String(raw);
  displayEl.textContent = String(shown);
  displayEl.classList.toggle('small', String(shown).length > 12);
  displayEl.scrollLeft = displayEl.scrollWidth;
}
function setExpression(value = '') { expressionEl.textContent = value || '\u00a0'; }
function clearCalculator() {
  setDisplay('0');
  setExpression();
  firstValue = null;
  firstShown = '';
  pendingOperation = null;
  waitingForNumber = false;
  justCalculated = false;
  calculatorError.textContent = '';
}
async function calculate(operation, values) {
  return window.calculatorRuntime.calculate(operation, values);
}

function addHistory(description, result) {
  history.unshift({description, result});
  history = history.slice(0, 4);
  renderHistory();
}
function renderHistory() {
  historyList.replaceChildren();
  if (!history.length) {
    const empty = document.createElement('div'); empty.className = 'empty-history';
    const icon = document.createElement('span'); icon.setAttribute('aria-hidden', 'true'); icon.textContent = '↶';
    const text = document.createElement('div'); text.textContent = 'Your calculations will appear here.';
    const small = document.createElement('small'); small.textContent = 'Go on, give it a try.'; text.appendChild(small);
    empty.append(icon, text); historyList.appendChild(empty); return;
  }
  history.forEach((item) => {
    const row = document.createElement('div'); row.className = 'history-row';
    const label = document.createElement('span'); label.textContent = item.description; label.title = item.description;
    const value = document.createElement('strong'); value.textContent = item.result; value.title = item.result;
    row.append(label, value); historyList.appendChild(row);
  });
}
$('clear-history').addEventListener('click', () => { history = []; renderHistory(); });

async function applyPending() {
  const rightShown = displayEl.textContent;
  const expression = `${firstShown} ${symbols[pendingOperation]} ${rightShown}`;
  try {
    const result = await calculate(pendingOperation, [firstValue, displayValue]);
    if (result.value === null) throw new Error('This result cannot be used in the calculator.');
    setDisplay(result.value, result.display);
    addHistory(expression, result.display);
    return expression;
  } catch (error) {
    calculatorError.textContent = error.message;
    return null;
  }
}
async function handleKey(key) {
  calculatorError.textContent = '';
  if (key === 'clear') { clearCalculator(); return; }
  if (/^\d$/.test(key)) {
    if (waitingForNumber || justCalculated) {
      if (justCalculated && !pendingOperation) setExpression();
      setDisplay(key); waitingForNumber = false; justCalculated = false;
    } else if (displayValue === '0') setDisplay(key);
    else if (displayValue === '-0') setDisplay(key === '0' ? '-0' : '-' + key);
    else if (displayValue.length < 100) setDisplay(displayValue + key);
    return;
  }
  if (key === 'decimal') {
    if (waitingForNumber || justCalculated) {
      if (justCalculated && !pendingOperation) setExpression();
      setDisplay('0.'); waitingForNumber = false; justCalculated = false;
    } else if (!displayValue.includes('.') && !/[eE]/.test(displayValue)) setDisplay(displayValue + '.');
    return;
  }
  if (key === 'sign') {
    if (waitingForNumber) { setDisplay('-0'); waitingForNumber = false; }
    else { setDisplay(displayValue.startsWith('-') ? displayValue.slice(1) : '-' + displayValue); justCalculated = false; }
    return;
  }
  if (key === 'backspace') {
    if (waitingForNumber || justCalculated) {
      setDisplay('0'); waitingForNumber = false; justCalculated = false;
      if (!pendingOperation) setExpression();
    } else {
      const next = displayValue.slice(0, -1);
      setDisplay(!next || next === '-' ? '0' : next);
    }
    return;
  }
  if (Object.hasOwn(symbols, key)) {
    if (pendingOperation && !waitingForNumber) {
      const expression = await applyPending();
      if (expression === null) return;
    }
    firstValue = displayValue;
    firstShown = displayEl.textContent;
    pendingOperation = key;
    setExpression(`${firstShown} ${symbols[key]}`);
    waitingForNumber = true; justCalculated = false;
    return;
  }
  if (key === 'equals' && pendingOperation && !waitingForNumber) {
    const expression = await applyPending();
    if (expression === null) return;
    setExpression(`${expression} =`);
    firstValue = null; pendingOperation = null;
    waitingForNumber = false; justCalculated = true;
  }
}
function queueKey(key) {
  if (!engineReady) return;
  keyQueue = keyQueue.then(() => handleKey(key)).catch(() => {
    calculatorError.textContent = 'Something went wrong. Please try again.';
  });
}
document.querySelectorAll('[data-key]').forEach((button) => button.addEventListener('click', () => queueKey(button.dataset.key)));
document.addEventListener('keydown', (event) => {
  const tag = event.target.tagName;
  if (tag === 'INPUT' || tag === 'SELECT' || tag === 'TEXTAREA' || event.ctrlKey || event.metaKey || event.altKey) return;
  const keys = {'+':'add', '-':'subtract', '*':'multiply', '/':'divide', '=':'equals', 'Enter':'equals', '.':'decimal', 'Backspace':'backspace', 'Escape':'clear', 'Delete':'clear'};
  const key = /^\d$/.test(event.key) ? event.key : keys[event.key];
  if (key) { event.preventDefault(); queueKey(key); }
});

function selectedOperation() { return operations.find((item) => item.id === operationSelect.value); }
function resetFunctionResult() {
  functionResult.textContent = 'Ready when you are';
  functionResult.classList.add('placeholder');
  functionError.textContent = '';
}
function renderGroups() {
  groupTabs.replaceChildren();
  ['Basics', 'Scientific', 'Geometry', 'Numbers'].forEach((group) => {
    const button = document.createElement('button');
    button.type = 'button'; button.className = 'tab' + (group === activeGroup ? ' active' : '');
    button.textContent = group; button.setAttribute('aria-pressed', group === activeGroup ? 'true' : 'false');
    button.addEventListener('click', () => { activeGroup = group; renderGroups(); renderChoices(); });
    groupTabs.appendChild(button);
  });
}
function renderChoices() {
  operationSelect.replaceChildren();
  operations.filter((item) => item.group === activeGroup).forEach((item) => {
    const option = document.createElement('option'); option.value = item.id; option.textContent = item.name;
    operationSelect.appendChild(option);
  });
  renderFields();
}
function renderFields() {
  const operation = selectedOperation();
  operationFields.replaceChildren(); resetFunctionResult();
  if (!operation) { $('function-summary').textContent = 'No operations are available.'; return; }
  $('function-summary').textContent = operation.summary;
  operation.fields.forEach((field, index) => {
    const container = document.createElement('div'); container.className = 'number-field';
    const label = document.createElement('label'); label.htmlFor = `operand-${index}`; label.textContent = field.label;
    const input = document.createElement('input'); input.id = `operand-${index}`; input.type = 'text';
    input.inputMode = field.integer ? 'numeric' : 'decimal'; input.placeholder = field.integer ? 'Enter a whole number' : 'Enter a number';
    input.autocomplete = 'off'; input.required = true;
    container.append(label, input); operationFields.appendChild(container);
  });
}
operationSelect.addEventListener('change', renderFields);
$('operation-form').addEventListener('submit', async (event) => {
  event.preventDefault();
  const operation = selectedOperation();
  if (!operation) return;
  const values = [...operationFields.querySelectorAll('input')].map((input) => input.value.trim());
  const button = event.currentTarget.querySelector('button[type="submit"]');
  button.disabled = true; functionError.textContent = '';
  try {
    const result = await calculate(operation.id, values);
    functionResult.classList.remove('placeholder'); functionResult.textContent = result.display;
    addHistory(`${operation.name} · ${values.join(', ')}`, result.display);
  } catch (error) {
    functionResult.classList.add('placeholder'); functionResult.textContent = 'Check your numbers';
    functionError.textContent = error.message;
  } finally { button.disabled = false; }
});

function setControlsReady(ready) {
  document.querySelectorAll('[data-key]').forEach((button) => { button.disabled = !ready; });
  operationSelect.disabled = !ready;
  $('operation-form').querySelector('button[type="submit"]').disabled = !ready;
}
async function initialise() {
  resetFunctionResult();
  setControlsReady(false);
  try {
    operations = await window.calculatorRuntime.getOperations();
    renderGroups(); renderChoices();
    engineReady = true; setControlsReady(true);
    $('runtime-status-text').textContent = 'READY TO CALCULATE';
    $('screen-ready-text').textContent = 'READY';
  } catch (error) {
    $('runtime-status').dataset.state = 'error';
    $('runtime-status-text').textContent = 'COULD NOT LOAD';
    $('screen-ready-text').textContent = 'NOT READY';
    $('function-summary').textContent = error.message || 'Could not load the calculator. Please refresh the page.';
    calculatorError.textContent = 'Please check your connection and refresh the page.';
  }
}
initialise();
