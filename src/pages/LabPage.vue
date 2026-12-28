<script setup>
import { useRoute } from "vue-router";
import {
  ref,
  reactive,
  computed,
  watch,
  nextTick,
  onMounted,
  onUnmounted,
} from "vue";
const apps = [
  ["📋", "Task board", "Move work from to-do to done"],
  ["💸", "Expense tracker", "Track spending with a live total"],
  ["🛒", "Point of sale", "Ring up a small shop order"],
  ["⏱️", "Focus timer", "25 minute work sessions"],
  ["🔐", "Password maker", "Strong random passwords"],
  ["💻", "Code playground", "Write HTML and see it live"],
  ["🎨", "Paint studio", "Draw and save your art"],
  ["🎹", "Synth piano", "Play it with your keyboard"],
  ["🧠", "Memory match", "Find all the pairs"],
  ["🐍", "Snake", "The classic, with arrows or buttons"],
];
const route = useRoute(),
  open = ref(
    Math.min(9, Math.max(0, Math.floor(Number(route.query.app)) || 0)),
  ),
  stage = ref(),
  canvas = ref();
function load(k, d) {
  try {
    return JSON.parse(localStorage.getItem(k)) ?? d;
  } catch {
    return d;
  }
}
function keep(k, v) {
  watch(
    v,
    (x) => {
      try {
        localStorage.setItem(k, JSON.stringify(x));
      } catch {}
    },
    { deep: true },
  );
  return v;
}
// tasks
const cols = ["To do", "Doing", "Done"],
  tasks = keep(
    "lab-tasks",
    ref(
      load("lab-tasks", [
        { t: "Design the screen", c: 0 },
        { t: "Build the API", c: 1 },
      ]),
    ),
  ),
  task = ref("");
function addTask() {
  if (task.value.trim()) tasks.value.push({ t: task.value.trim(), c: 0 });
  task.value = "";
}
// money
const costs = keep("lab-costs", ref(load("lab-costs", []))),
  what = ref(""),
  amount = ref();
const spent = computed(() => costs.value.reduce((a, c) => a + c.a, 0)),
  top = computed(() => Math.max(1, ...costs.value.map((c) => c.a)));
function addCost() {
  if (what.value && amount.value > 0) {
    costs.value.push({ n: what.value, a: Number(amount.value) });
    what.value = "";
    amount.value = null;
  }
}
// shop
const menu = [
    ["Tea", 0.5],
    ["Coffee", 1],
    ["Sambusa", 0.75],
    ["Juice", 1.5],
    ["Rice plate", 3],
    ["Water", 0.25],
  ],
  cart = reactive({}),
  paid = ref("");
const total = computed(() =>
  menu.reduce((a, [n, p]) => a + p * (cart[n] || 0), 0),
);
function checkout() {
  paid.value = `Paid $${total.value.toFixed(2)}. Thank you!`;
  Object.keys(cart).forEach((k) => delete cart[k]);
}
// timer
const left = ref(1500),
  running = ref(false);
let timer;
const clock = computed(
  () =>
    `${String(Math.floor(left.value / 60)).padStart(2, "0")}:${String(left.value % 60).padStart(2, "0")}`,
);
function toggle() {
  running.value = !running.value;
  clearInterval(timer);
  if (!running.value) return;
  const end = Date.now() + left.value * 1000;
  timer = setInterval(() => {
    left.value = Math.max(0, Math.round((end - Date.now()) / 1000));
    if (!left.value) {
      running.value = false;
      clearInterval(timer);
    }
  }, 250);
}
function resetTimer() {
  clearInterval(timer);
  running.value = false;
  left.value = 1500;
}
// password
const size = ref(16),
  pass = ref(""),
  copied = ref(false);
function make() {
  const c = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789!@#$%&*?",
    max = 256 - (256 % c.length);
  let out = "";
  while (out.length < size.value) {
    const n = crypto.getRandomValues(new Uint8Array(1))[0];
    if (n < max) out += c[n % c.length];
  }
  pass.value = out;
  copied.value = false;
}
async function copy() {
  try {
    await navigator.clipboard.writeText(pass.value);
    copied.value = true;
  } catch {}
}
make();
// code
const code = ref(
  "<style>h1{font-family:sans-serif;color:#08744c}</style>\n<h1>Hello from my lab</h1>\n<button onclick=\"this.textContent='It works!'\">Click me</button>",
);
// paint
const colour = ref("#08744c"),
  brush = ref(6);
let drawing = false;
function point(e) {
  const c = canvas.value,
    r = c.getBoundingClientRect();
  return [
    ((e.clientX - r.left) * c.width) / r.width,
    ((e.clientY - r.top) * c.height) / r.height,
  ];
}
function down(e) {
  drawing = true;
  const x = canvas.value.getContext("2d");
  x.beginPath();
  x.moveTo(...point(e));
}
function drag(e) {
  if (!drawing) return;
  const x = canvas.value.getContext("2d");
  Object.assign(x, {
    strokeStyle: colour.value,
    lineWidth: brush.value,
    lineCap: "round",
  });
  x.lineTo(...point(e));
  x.stroke();
}
function save() {
  const a = document.createElement("a");
  a.href = canvas.value.toDataURL();
  a.download = "art.png";
  a.click();
}
function wipe() {
  canvas.value.getContext("2d").clearRect(0, 0, 800, 420);
}
// synth: keys A to K play white notes, W E T Y U play black notes
const keyMap = "awsedftgyhujk",
  names = [
    "C",
    "C#",
    "D",
    "D#",
    "E",
    "F",
    "F#",
    "G",
    "G#",
    "A",
    "A#",
    "B",
    "C",
  ];
const piano = names.map((n, i) => ({
  n,
  i,
  key: keyMap[i],
  black: n.includes("#"),
  left: names.slice(0, i).filter((x) => !x.includes("#")).length,
}));
const wave = ref("triangle"),
  octave = ref(4),
  sustain = ref(1.2),
  lit = reactive({}),
  recording = ref(false),
  take = ref([]),
  scope = ref();
let audio,
  analyser,
  frame,
  began = 0,
  queue = [];
function setup() {
  if (!audio) {
    audio = new AudioContext();
    analyser = audio.createAnalyser();
    analyser.fftSize = 1024;
    analyser.connect(audio.destination);
  }
  audio.resume();
  if (!frame) draw();
}
function draw() {
  const c = scope.value;
  if (!c) {
    frame = 0;
    return;
  }
  const x = c.getContext("2d"),
    d = new Uint8Array(analyser.fftSize);
  analyser.getByteTimeDomainData(d);
  x.clearRect(0, 0, c.width, c.height);
  const g = x.createLinearGradient(0, 0, c.width, 0);
  g.addColorStop(0, "#2fe39a");
  g.addColorStop(0.5, "#2b9fe0");
  g.addColorStop(1, "#a58bff");
  x.strokeStyle = g;
  x.lineWidth = 4;
  x.shadowColor = "#2fe39a";
  x.shadowBlur = 16;
  x.beginPath();
  d.forEach((v, i) =>
    x.lineTo((i / (d.length - 1)) * c.width, c.height / 2 + (v - 128) * 1.8),
  );
  x.stroke();
  frame = requestAnimationFrame(draw);
}
function play(i, oct = octave.value) {
  setup();
  const o = audio.createOscillator(),
    g = audio.createGain(),
    t = audio.currentTime,
    len = Number(sustain.value);
  o.type = wave.value;
  o.frequency.value = 440 * 2 ** ((i - 9) / 12 + oct - 4);
  g.gain.setValueAtTime(0.0001, t);
  g.gain.exponentialRampToValueAtTime(0.22, t + 0.01);
  g.gain.exponentialRampToValueAtTime(0.001, t + len);
  o.connect(g).connect(analyser);
  o.start();
  o.stop(t + len);
  lit[i] = true;
  setTimeout(() => (lit[i] = false), 180);
  if (recording.value)
    take.value.push({ i, oct, at: performance.now() - began });
}
function hush() {
  queue.forEach(clearTimeout);
  queue = [];
}
function record() {
  hush();
  recording.value = !recording.value;
  if (recording.value) {
    take.value = [];
    began = performance.now();
  }
}
function replay() {
  hush();
  recording.value = false;
  queue = take.value.map((n) => setTimeout(() => play(n.i, n.oct), n.at));
}
function demo() {
  hush();
  setup();
  queue = [0, 4, 7, 12, 7, 4, 2, 5, 9, 12, 9, 5, 4, 7, 11, 12].map((i, k) =>
    setTimeout(() => play(i), k * 170),
  );
}
function shift(d) {
  octave.value = Math.min(6, Math.max(2, octave.value + d));
}
// memory
const cards = ref([]),
  picks = ref([]),
  moves = ref(0);
let flipBack;
function deal() {
  clearTimeout(flipBack);
  const a = ["🚀", "🌙", "🔥", "🌊", "🌵", "⚡", "🍋", "🎧"];
  cards.value = [...a, ...a]
    .map((f) => ({ f, r: Math.random() }))
    .sort((a, b) => a.r - b.r);
  picks.value = [];
  moves.value = 0;
}
function flip(c) {
  if (c.up || picks.value.length === 2) return;
  c.up = true;
  picks.value.push(c);
  if (picks.value.length < 2) return;
  moves.value++;
  const [a, b] = picks.value;
  if (a.f === b.f) picks.value = [];
  else
    flipBack = setTimeout(() => {
      a.up = b.up = false;
      picks.value = [];
    }, 700);
}
deal();
// snake
const snake = ref([]),
  food = ref(0),
  score = ref(0),
  over = ref(false),
  playing = ref(false);
let dir = [1, 0],
  moved = [1, 0],
  loop;
const cells = computed(() => {
  const s = new Set(snake.value);
  return Array.from({ length: 225 }, (_, i) =>
    s.has(i) ? "body" : i === food.value ? "food" : "",
  );
});
function drop() {
  do food.value = Math.floor(Math.random() * 225);
  while (snake.value.includes(food.value));
}
function turn(x, y) {
  if (x !== -moved[0] || y !== -moved[1]) dir = [x, y];
}
function step() {
  const h = snake.value[0],
    x = (h % 15) + dir[0],
    y = Math.floor(h / 15) + dir[1],
    n = y * 15 + x,
    eat = n === food.value;
  moved = dir;
  if (
    x < 0 ||
    x > 14 ||
    y < 0 ||
    y > 14 ||
    (eat ? snake.value : snake.value.slice(0, -1)).includes(n)
  ) {
    over.value = true;
    playing.value = false;
    clearInterval(loop);
    return;
  }
  snake.value.unshift(n);
  if (eat) {
    score.value++;
    drop();
  } else snake.value.pop();
}
function start() {
  clearInterval(loop);
  snake.value = [112, 111, 110];
  dir = moved = [1, 0];
  score.value = 0;
  over.value = false;
  playing.value = true;
  drop();
  loop = setInterval(step, 160);
}
function keys(e) {
  if (open.value === 7) {
    if (
      e.repeat ||
      e.ctrlKey ||
      e.metaKey ||
      e.altKey ||
      e.target.matches("input,select,textarea")
    )
      return;
    const k = e.key.toLowerCase(),
      i = keyMap.indexOf(k);
    if (k.length === 1 && i > -1) play(i);
    else if (k === "z") shift(-1);
    else if (k === "x") shift(1);
    return;
  }
  const d = {
    ArrowUp: [0, -1],
    ArrowDown: [0, 1],
    ArrowLeft: [-1, 0],
    ArrowRight: [1, 0],
  }[e.key];
  if (d && playing.value && open.value === 9) {
    e.preventDefault();
    turn(...d);
  }
}
addEventListener("keydown", keys);
onMounted(() => {
  if (route.query.app !== undefined)
    setTimeout(() => stage.value?.scrollIntoView(), 350);
});
function pick(i) {
  clearInterval(loop);
  playing.value = false;
  drawing = false;
  hush();
  recording.value = false;
  open.value = i;
  nextTick(() => stage.value.scrollIntoView({ behavior: "smooth" }));
}
onUnmounted(() => {
  clearInterval(timer);
  clearInterval(loop);
  clearTimeout(flipBack);
  removeEventListener("keydown", keys);
  hush();
  cancelAnimationFrame(frame);
  audio?.close();
});
</script>
<template>
  <section class="wrap lab">
    <h1>The Lab</h1>
    <p class="muted">Ten working projects. Pick one and use it.</p>
    <div class="list">
      <button
        v-for="(a, i) in apps"
        :key="a[1]"
        class="glass pick"
        :aria-pressed="open === i"
        @click="pick(i)"
      >
        <span>{{ a[0] }}</span
        ><strong>{{ a[1] }}</strong
        ><small class="muted">{{ a[2] }}</small>
      </button>
    </div>
    <div ref="stage" class="glass stage">
      <h2>{{ apps[open][1] }}</h2>
      <template v-if="open === 0"
        ><form @submit.prevent="addTask">
          <input
            v-model="task"
            aria-label="New task"
            placeholder="New task"
          /><button class="primary-button">Add</button>
        </form>
        <div class="board">
          <div v-for="(c, n) in cols" :key="c">
            <h3>{{ c }}</h3>
            <template v-for="(t, i) in tasks" :key="i"
              ><div v-if="t.c === n" class="item">
                {{ t.t
                }}<span
                  ><button
                    v-if="n < 2"
                    aria-label="Move forward"
                    @click="t.c++"
                  >
                    →</button
                  ><button aria-label="Delete" @click="tasks.splice(i, 1)">
                    ×
                  </button></span
                >
              </div></template
            >
          </div>
        </div></template
      >
      <template v-else-if="open === 1"
        ><form @submit.prevent="addCost">
          <input
            v-model="what"
            aria-label="Expense"
            placeholder="What for?"
          /><input
            v-model="amount"
            type="number"
            min="0"
            step="0.01"
            aria-label="Amount"
            placeholder="Amount"
          /><button class="primary-button">Add</button>
        </form>
        <p class="big">${{ spent.toFixed(2) }}</p>
        <div v-for="(c, i) in costs" :key="i" class="item">
          <span>{{ c.n }}</span
          ><i :style="{ width: (c.a / top) * 40 + '%' }"></i
          ><span
            >${{ c.a.toFixed(2) }}
            <button aria-label="Delete" @click="costs.splice(i, 1)">
              ×
            </button></span
          >
        </div></template
      >
      <template v-else-if="open === 2"
        ><div class="tiles">
          <button
            v-for="m in menu"
            :key="m[0]"
            @click="
              cart[m[0]] = (cart[m[0]] || 0) + 1;
              paid = '';
            "
          >
            {{ m[0] }}<br />${{ m[1].toFixed(2) }}
          </button>
        </div>
        <div v-for="(q, n) in cart" :key="n" class="item">
          {{ n }} × {{ q
          }}<button aria-label="Remove" @click="delete cart[n]">×</button>
        </div>
        <p class="big">${{ total.toFixed(2) }}</p>
        <button class="primary-button" :disabled="!total" @click="checkout">
          Checkout
        </button>
        <p aria-live="polite">{{ paid }}</p></template
      >
      <div v-else-if="open === 3" class="mid">
        <p class="huge">{{ clock }}</p>
        <progress max="1500" :value="1500 - left"></progress>
        <div>
          <button class="primary-button" @click="toggle">
            {{ running ? "Pause" : "Start" }}
          </button>
          <button class="secondary-button" @click="resetTimer">Reset</button>
        </div>
      </div>
      <div v-else-if="open === 4" class="mid">
        <code>{{ pass }}</code
        ><label
          >Length {{ size
          }}<input
            v-model.number="size"
            type="range"
            min="8"
            max="32"
            @input="make"
        /></label>
        <div>
          <button class="primary-button" @click="make">New</button>
          <button class="secondary-button" @click="copy">
            {{ copied ? "Copied" : "Copy" }}
          </button>
        </div>
      </div>
      <div v-else-if="open === 5" class="split2">
        <textarea
          v-model="code"
          rows="12"
          spellcheck="false"
          aria-label="HTML code"
        ></textarea
        ><iframe
          :srcdoc="code"
          sandbox="allow-scripts"
          title="Live preview"
        ></iframe>
      </div>
      <template v-else-if="open === 6"
        ><div class="bar">
          <input v-model="colour" type="color" aria-label="Colour" /><input
            v-model="brush"
            type="range"
            min="2"
            max="40"
            aria-label="Brush size"
          /><button class="chip" @click="wipe">Clear</button
          ><button class="chip" @click="save">Save PNG</button>
        </div>
        <canvas
          ref="canvas"
          width="800"
          height="420"
          @pointerdown="down"
          @pointermove="drag"
          @pointerup="drawing = false"
          @pointerleave="drawing = false"
        ></canvas
      ></template>
      <div v-else-if="open === 7" class="mid">
        <canvas
          ref="scope"
          class="scope"
          width="900"
          height="160"
          aria-hidden="true"
        ></canvas>
        <div class="bar">
          <select v-model="wave" aria-label="Sound">
            <option>triangle</option>
            <option>sine</option>
            <option>square</option>
            <option>sawtooth</option></select
          ><button class="chip" aria-label="Octave down" @click="shift(-1)">
            Z −</button
          ><span>Octave {{ octave }}</span
          ><button class="chip" aria-label="Octave up" @click="shift(1)">
            X +</button
          ><label
            >Sustain
            <input v-model="sustain" type="range" min="0.3" max="3" step="0.1"
          /></label>
        </div>
        <div class="piano">
          <button
            v-for="k in piano"
            :key="k.i"
            :class="{ black: k.black, lit: lit[k.i] }"
            :style="k.black ? { left: k.left * 12.5 + '%' } : null"
            :aria-label="k.n"
            @pointerdown="play(k.i)"
            @keydown.enter="play(k.i)"
          >
            <b>{{ k.n }}</b
            ><small>{{ k.key.toUpperCase() }}</small>
          </button>
        </div>
        <div class="bar">
          <button class="chip" :aria-pressed="recording" @click="record">
            {{ recording ? "■ Stop" : "● Record" }}</button
          ><button class="chip" :disabled="!take.length" @click="replay">
            ▶ Play recording</button
          ><button class="chip" @click="demo">✨ Demo</button>
        </div>
        <p class="muted">
          Play with A to K. Black keys are W, E, T, Y, U. Change octave with Z
          and X.
        </p>
      </div>
      <div v-else-if="open === 8" class="mid">
        <p>
          Moves: {{ moves }}
          <span v-if="cards.every((c) => c.up)">— you won!</span>
        </p>
        <div class="memory">
          <button
            v-for="(c, i) in cards"
            :key="i"
            @click="flip(c)"
            :aria-label="c.up ? c.f : 'Hidden card'"
          >
            {{ c.up ? c.f : "?" }}
          </button>
        </div>
        <button class="chip" @click="deal">New game</button>
      </div>
      <div v-else class="mid">
        <p>Score: {{ score }} <span v-if="over">— game over</span></p>
        <div class="grid15">
          <i v-for="(c, i) in cells" :key="i" :class="c"></i>
        </div>
        <button class="primary-button" @click="start">
          {{ playing ? "Restart" : "Play" }}
        </button>
        <div class="bar">
          <button class="chip" @click="turn(-1, 0)">←</button
          ><button class="chip" @click="turn(0, -1)">↑</button
          ><button class="chip" @click="turn(0, 1)">↓</button
          ><button class="chip" @click="turn(1, 0)">→</button>
        </div>
      </div>
    </div>
  </section>
</template>
<style scoped>
.lab {
  padding-block: 70px;
}
.lab h1 {
  font-size: clamp(48px, 8vw, 96px);
}
.glass {
  background: color-mix(in srgb, var(--card) 45%, transparent);
  border: 1px solid color-mix(in srgb, var(--ink) 16%, transparent);
  backdrop-filter: blur(22px);
  border-radius: 28px;
  color: inherit;
  box-shadow:
    inset 0 1px 0 #ffffff33,
    0 20px 50px #0002;
}
.list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 14px;
  margin: 36px 0;
}
.pick {
  display: grid;
  gap: 6px;
  text-align: left;
  padding: 22px;
  transition: translate 0.2s;
}
.pick:hover {
  translate: 0 -6px;
}
.pick span {
  font-size: 34px;
}
.pick[aria-pressed="true"] {
  border-color: var(--accent);
  box-shadow: 0 0 30px color-mix(in srgb, var(--accent) 40%, transparent);
}
.stage {
  padding: clamp(18px, 4vw, 40px);
  min-height: 480px;
  scroll-margin-top: 90px;
}
.stage h2 {
  font-size: 36px;
  margin-bottom: 24px;
}
form,
.bar {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 18px;
}
.board {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 14px;
}
.item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  padding: 12px;
  margin-top: 8px;
  border: 1px solid var(--line);
  border-radius: 14px;
}
.item i {
  height: 8px;
  background: var(--accent);
  border-radius: 9px;
  margin-left: auto;
}
.item button {
  background: none;
  border: 0;
  color: inherit;
  font-size: 20px;
  padding: 0 8px;
}
.tiles {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(130px, 1fr));
  gap: 10px;
}
.tiles button,
.memory button,
.piano button {
  background: var(--card);
  color: inherit;
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 18px;
}
.big {
  font-size: 44px;
  font-weight: 700;
  margin: 20px 0;
}
.huge {
  font-size: clamp(70px, 16vw, 160px);
  font-weight: 700;
}
.mid {
  display: grid;
  justify-items: center;
  gap: 20px;
  text-align: center;
}
.mid code {
  font-size: clamp(16px, 3.5vw, 32px);
  word-break: break-all;
}
progress {
  width: min(400px, 100%);
  accent-color: var(--accent);
}
.split2 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 14px;
}
iframe {
  width: 100%;
  min-height: 280px;
  background: #fff;
  border: 0;
  border-radius: 16px;
}
canvas {
  width: 100%;
  background: #fff;
  border-radius: 18px;
  touch-action: none;
}
.scope {
  background: #04100c !important;
  max-width: 900px;
}
.piano {
  position: relative;
  display: flex;
  width: 100%;
  max-width: 900px;
  height: 240px;
  user-select: none;
  touch-action: manipulation;
}
.piano button {
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  align-items: center;
  flex: 1;
  margin: 0 1px;
  padding: 0 0 12px;
  background: linear-gradient(#fff, #dfeae4);
  color: #0b1c14;
  border: 0;
  border-radius: 0 0 14px 14px;
  transition:
    transform 0.08s,
    box-shadow 0.08s;
}
.piano button.black {
  position: absolute;
  z-index: 1;
  width: 8%;
  height: 60%;
  margin-left: -4%;
  background: linear-gradient(#26332d, #050a08);
  color: #fff;
  border-radius: 0 0 10px 10px;
}
.piano button.lit,
.piano button:active {
  background: linear-gradient(#2fe39a, #2b9fe0);
  box-shadow: 0 0 34px #2fe39a;
  transform: translateY(5px);
}
.memory {
  display: grid;
  grid-template-columns: repeat(4, 72px);
  gap: 10px;
}
.memory button {
  height: 72px;
  padding: 0;
  font-size: 28px;
}
.grid15 {
  display: grid;
  grid-template-columns: repeat(15, 1fr);
  gap: 2px;
  width: min(360px, 100%);
  aspect-ratio: 1;
}
.grid15 i {
  background: var(--line);
  border-radius: 3px;
}
.grid15 .body {
  background: var(--accent);
}
.grid15 .food {
  background: #ff6b6b;
}
</style>
