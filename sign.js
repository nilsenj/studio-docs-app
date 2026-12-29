// The page on the front of the site can be signed. Nothing leaves the browser.
const box = document.querySelector('.sign');
const canvas = box.querySelector('canvas');
const typed = box.querySelector('.typed');
const name = document.querySelector('#name');
const date = document.querySelector('.under output');
const pen = canvas.getContext('2d');
let strokes = [];
let current = null;

function draw() {
  const ratio = window.devicePixelRatio || 1;
  const { clientWidth: w, clientHeight: h } = canvas;
  canvas.width = w * ratio;
  canvas.height = h * ratio;
  pen.scale(ratio, ratio);
  pen.lineWidth = 2.6;
  pen.lineCap = pen.lineJoin = 'round';
  pen.strokeStyle = pen.fillStyle = '#1948b8';
  for (const stroke of strokes) {
    pen.beginPath();
    pen.moveTo(...stroke[0]);
    if (stroke.length === 1) pen.lineTo(stroke[0][0] + 0.1, stroke[0][1]);
    // Curves through the midpoints keep a fast line smooth.
    for (let i = 1; i < stroke.length; i++) {
      const [x, y] = stroke[i - 1];
      const [nx, ny] = stroke[i];
      pen.quadraticCurveTo(x, y, (x + nx) / 2, (y + ny) / 2);
    }
    pen.stroke();
  }
  typed.textContent = name.value;
  // A long name shrinks to fit the line.
  typed.style.fontSize = '';
  const room = box.clientWidth - 44;
  if (typed.scrollWidth > room) typed.style.fontSize = `${(48 * room) / typed.scrollWidth}px`;
  const signed = strokes.length > 0 || name.value.trim() !== '';
  box.classList.toggle('done', signed);
  date.textContent = signed
    ? new Date().toLocaleDateString(document.documentElement.lang === 'uk' ? 'uk' : 'en-GB', { day: 'numeric', month: 'long', year: 'numeric' })
    : '';
}

const point = (event) => {
  const area = canvas.getBoundingClientRect();
  return [event.clientX - area.left, event.clientY - area.top];
};
box.addEventListener('pointerdown', (event) => {
  if (event.button !== 0) return;
  event.preventDefault();
  box.setPointerCapture(event.pointerId);
  if (name.value) name.value = '';
  current = [point(event)];
  strokes.push(current);
  draw();
});
box.addEventListener('pointermove', (event) => {
  if (!current) return;
  current.push(point(event));
  draw();
});
for (const end of ['pointerup', 'pointercancel']) box.addEventListener(end, () => (current = null));
name.addEventListener('input', () => {
  strokes = [];
  draw();
});
document.querySelector('#clear').addEventListener('click', () => {
  strokes = [];
  name.value = '';
  draw();
});
window.addEventListener('resize', draw);
draw();
