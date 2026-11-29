const display = document.getElementById("display");
let expression = "";

function refresh() {
  display.value = expression;
}

function addValue(value) {
  expression += value;
  refresh();
}

function clearAll() {
  expression = "";
  refresh();
}

function calculate() {
  if (!expression.trim()) return;
  // فقط اعداد و عملگرهای مجاز اجازه محاسبه دارند.
  if (!/^[0-9+*/().\-\s]+$/.test(expression)) {
    display.value = "عبارت نامعتبر";
    expression = "";
    return;
  }
  try {
    const result = Function('"use strict"; return (' + expression + ')')();
    if (!Number.isFinite(result)) throw new Error("نتیجه نامعتبر");
    expression = String(Number(result.toPrecision(12)));
    refresh();
  } catch {
    display.value = "خطا";
    expression = "";
  }
}

function factorial() {
  if (!expression.trim()) return;
  try {
    const n = Number(expression);
    if (!Number.isInteger(n) || n < 0 || n > 170) throw new Error();
    let result = 1;
    for (let i = 2; i <= n; i++) result *= i;
    expression = String(result);
    refresh();
  } catch {
    display.value = "ورودی فاکتوریل نامعتبر";
    expression = "";
  }
}

function trig(kind) {
  if (!expression.trim()) return;
  const angle = Number(expression);
  if (!Number.isFinite(angle)) {
    display.value = "ورودی نامعتبر";
    expression = "";
    return;
  }
  const radians = angle * Math.PI / 180;
  const result = kind === "sin" ? Math.sin(radians) : Math.cos(radians);
  expression = String(Number(result.toPrecision(12)));
  refresh();
}

document.querySelectorAll("button").forEach(button => {
  button.addEventListener("click", () => {
    const value = button.dataset.value;
    const action = button.dataset.action;
    if (value !== undefined) addValue(value);
    else if (action === "clear") clearAll();
    else if (action === "equal") calculate();
    else if (action === "factorial") factorial();
    else if (action === "sin" || action === "cos") trig(action);
  });
});

document.addEventListener("keydown", event => {
  if (/^[0-9()+*/.-]$/.test(event.key)) addValue(event.key);
  else if (event.key === "Enter" || event.key === "=") calculate();
  else if (event.key === "Escape") clearAll();
  else if (event.key === "Backspace") {
    expression = expression.slice(0, -1);
    refresh();
  }
});
