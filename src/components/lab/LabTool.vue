<script setup>
import { ref, computed, onUnmounted, onMounted } from "vue";
const props = defineProps({ kind: String });
const a = ref(30),
  b = ref(30),
  c = ref(45),
  d = ref(0),
  color = ref("#76d8a5"),
  color2 = ref("#183f35"),
  text = ref("Interfaces in motion."),
  status = ref(""),
  runKey = ref(0),
  played = ref(false),
  pos = ref({ x: 0, y: 0 }),
  spring = ref(0),
  springing = ref(false),
  json = ref('{"name":"Abdikarim","stack":["Vue","Tailwind"]}'),
  jsonError = ref(""),
  palette = ref(["#143329", "#367459", "#85c9a6", "#e2f0dd", "#f9d69d"]),
  tab = ref(0),
  period = ref("Week"),
  items = ref([
    { id: 1, title: "Sketch interface", col: 0 },
    { id: 2, title: "Build navigation", col: 1 },
    { id: 3, title: "Review layout", col: 2 },
  ]),
  dragId = ref(null),
  phase = ref("idle"),
  reaction = ref(null),
  best = ref(null),
  typing = ref(""),
  typingStart = ref(null),
  clock = ref(0),
  laps = ref([]),
  running = ref(false);
let timer, raf, interval, started, triggered;
const phrase = "Good interfaces make complex tasks feel simple.";
const easing = computed(
  () =>
    `cubic-bezier(${a.value / 100}, ${b.value / 100}, ${c.value / 100}, ${d.value / 100})`,
);
const gradient = computed(
  () => `linear-gradient(${a.value * 3.6}deg, ${color.value}, ${color2.value})`,
);
const shadow = computed(
  () =>
    `${a.value - 50}px ${b.value - 50}px ${c.value}px ${d.value - 10}px ${color.value}80`,
);
const gridCSS = computed(
  () =>
    `display: grid; grid-template-columns: repeat(${Math.max(1, Math.ceil(a.value / 20))}, 1fr); gap: ${b.value}px;`,
);
function luminance(hex) {
  const channels = hex
    .match(/\w\w/g)
    .map((x) => parseInt(x, 16) / 255)
    .map((x) => (x <= 0.04045 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4));
  return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2];
}
const contrast = computed(() => {
  const x = luminance(color.value),
    y = luminance(color2.value);
  return ((Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05)).toFixed(2);
});
const accuracy = computed(() =>
  typing.value.length
    ? Math.round(
        (100 * [...typing.value].filter((x, i) => x === phrase[i]).length) /
          typing.value.length,
      )
    : 0,
);
const wpm = computed(() =>
  typingStart.value
    ? Math.round(
        typing.value.length /
          5 /
          Math.max((clock.value - typingStart.value) / 60000, 0.016),
      )
    : 0,
);
const formatted = computed(
  () =>
    Math.floor(clock.value / 60000)
      .toString()
      .padStart(2, "0") +
    ":" +
    Math.floor((clock.value / 1000) % 60)
      .toString()
      .padStart(2, "0") +
    "." +
    Math.floor((clock.value % 1000) / 10)
      .toString()
      .padStart(2, "0"),
);
async function copy(x) {
  try {
    await navigator.clipboard.writeText(x);
    status.value = "Copied";
  } catch {
    status.value = "Clipboard unavailable; select the text to copy.";
  }
}
function format(min) {
  try {
    json.value = JSON.stringify(JSON.parse(json.value), null, min ? 0 : 2);
    jsonError.value = "Valid JSON";
  } catch (e) {
    jsonError.value = e.message;
  }
}
function generate() {
  palette.value = Array.from(
    { length: 5 },
    () =>
      "#" +
      Math.floor(Math.random() * 16777216)
        .toString(16)
        .padStart(6, "0"),
  );
}
function magnetic(e) {
  const r = e.currentTarget.getBoundingClientRect();
  pos.value = {
    x: (e.clientX - r.left - r.width / 2) * 0.18,
    y: (e.clientY - r.top - r.height / 2) * 0.18,
  };
}
function launch() {
  cancelAnimationFrame(raf);
  springing.value = true;
  let x = 0,
    v = 0,
    last = performance.now(),
    start = last;
  function tick(now) {
    const dt = Math.min((now - last) / 1000, 0.025);
    last = now;
    const k = 15 + a.value * 3,
      damper = 2 + b.value * 0.19;
    v += (k * (1 - x) - damper * v) * dt;
    x += v * dt;
    spring.value = x;
    if (now - start < 5000 && (Math.abs(1 - x) > 0.001 || Math.abs(v) > 0.001))
      raf = requestAnimationFrame(tick);
    else {
      spring.value = 1;
      springing.value = false;
    }
  }
  raf = requestAnimationFrame(tick);
}
function drop(col, id = dragId.value) {
  const item = items.value.find((i) => i.id === id);
  if (item) item.col = col;
  dragId.value = null;
}
function reactionClick() {
  if (phase.value === "idle" || phase.value === "done") {
    phase.value = "wait";
    reaction.value = null;
    timer = setTimeout(
      () => {
        phase.value = "go";
        triggered = performance.now();
      },
      1200 + Math.random() * 2500,
    );
  } else if (phase.value === "wait") {
    clearTimeout(timer);
    phase.value = "done";
    status.value = "Too early. Try again.";
  } else {
    reaction.value = Math.round(performance.now() - triggered);
    best.value =
      best.value === null
        ? reaction.value
        : Math.min(best.value, reaction.value);
    phase.value = "done";
    status.value = "";
  }
}
function typingInput() {
  if (!typingStart.value) {
    typingStart.value = performance.now();
    clock.value = typingStart.value;
    interval = setInterval(() => (clock.value = performance.now()), 100);
  }
  if (typing.value === phrase) {
    clearInterval(interval);
    clock.value = performance.now();
    status.value = "Finished!";
  }
}
function resetTyping() {
  clearInterval(interval);
  typing.value = "";
  typingStart.value = null;
  clock.value = 0;
  status.value = "";
}
function stopwatch() {
  if (running.value) {
    clearInterval(interval);
    clock.value = performance.now() - started;
    running.value = false;
  } else {
    started = performance.now() - clock.value;
    running.value = true;
    interval = setInterval(
      () => (clock.value = performance.now() - started),
      30,
    );
  }
}
function resetWatch() {
  clearInterval(interval);
  clock.value = 0;
  running.value = false;
  laps.value = [];
}
function lap() {
  laps.value.unshift(formatted.value);
}
const bars = computed(() =>
  period.value === "Week"
    ? [42, 67, 34, 88, 58, 79, 52]
    : period.value === "Month"
      ? [71, 39, 81, 95]
      : [25, 40, 58, 43, 62, 74, 69, 86, 78, 91, 82, 100],
);
onMounted(() => {
  if (props.kind === "easing") {
    a.value = 25;
    b.value = 10;
    c.value = 25;
    d.value = 100;
  }
  if (props.kind === "grid") {
    a.value = 60;
    b.value = 12;
  }
  if (props.kind === "shadow") {
    a.value = 50;
    b.value = 62;
    c.value = 30;
    d.value = 10;
    color.value = "#000000";
  }
});
onUnmounted(() => {
  clearTimeout(timer);
  clearInterval(interval);
  cancelAnimationFrame(raf);
});
</script>
<template>
  <div class="lab-tool">
    <template v-if="kind === 'shape'"
      ><div class="tool-stage">
        <div
          class="shape"
          :style="{
            borderRadius: a + '%',
            transform:
              'rotate(' + b * 3.6 + 'deg) scale(' + (0.5 + c / 100) + ')',
            background: color,
          }"
        />
      </div>
      <div class="controls">
        <label
          >Roundness {{ a }}%
          <input v-model.number="a" type="range" min="0" max="50" /></label
        ><label>Rotation <input v-model.number="b" type="range" /></label
        ><label>Scale <input v-model.number="c" type="range" /></label
        ><label>Color <input v-model="color" type="color" /></label></div
    ></template>
    <template v-else-if="kind === 'easing'"
      ><div class="tool-stage curve-stage">
        <svg viewBox="0 0 200 120" role="img" aria-label="Bezier easing curve">
          <path d="M20 100 H180 V10" fill="none" stroke="#718278" />
          <path
            :d="
              'M20 100 C' +
              (20 + a * 1.6) +
              ' ' +
              (100 - b * 0.9) +
              ' ' +
              (20 + c * 1.6) +
              ' ' +
              (100 - d * 0.9) +
              ' 180 10'
            "
            stroke="#9de0b9"
            stroke-width="3"
            fill="none"
          />
        </svg>
        <div class="motion-track">
          <i
            :key="runKey"
            class="easing-dot"
            :style="{ animationTimingFunction: easing }"
          />
        </div>
      </div>
      <div class="controls">
        <label v-for="(name, i) in ['x1', 'y1', 'x2', 'y2']" :key="name"
          >{{ name }} {{ [a, b, c, d][i] / 100
          }}<input
            type="range"
            min="0"
            max="100"
            :value="[a, b, c, d][i]"
            @input="
              i === 0
                ? (a = +$event.target.value)
                : i === 1
                  ? (b = +$event.target.value)
                  : i === 2
                    ? (c = +$event.target.value)
                    : (d = +$event.target.value)
            " /></label
        ><button class="chip" @click="runKey++">Replay</button>
      </div>
      <div class="code-output">
        <code>{{ easing }}</code
        ><button class="chip" @click="copy(easing)">Copy CSS</button>
      </div></template
    >
    <template v-else-if="kind === 'spring'"
      ><div class="tool-stage">
        <div class="motion-track">
          <i
            class="spring-dot"
            :style="{ left: Math.max(0, Math.min(95, spring * 75)) + '%' }"
          />
        </div>
      </div>
      <div class="controls">
        <label>Stiffness <input v-model.number="a" type="range" /></label
        ><label>Damping <input v-model.number="b" type="range" /></label
        ><button class="primary-button" @click="launch">
          {{ springing ? "Restart" : "Launch spring" }}
        </button>
      </div></template
    >
    <template v-else-if="kind === 'magnetic'"
      ><div
        class="tool-stage magnetic-stage"
        @pointermove="magnetic"
        @pointerleave="pos = { x: 0, y: 0 }"
      >
        <button
          class="primary-button magnetic"
          :style="{ transform: 'translate(' + pos.x + 'px,' + pos.y + 'px)' }"
          @click="played = !played"
        >
          {{ played ? "Nice!" : "Move near me" }}
        </button>
      </div>
      <p class="muted">
        Pointer movement shifts the button within the stage; click to change its
        state.
      </p></template
    >
    <template v-else-if="kind === 'text'"
      ><div class="tool-stage">
        <div
          :key="runKey"
          class="text-study"
          :style="{ animationDuration: 0.4 + a / 50 + 's' }"
        >
          {{ text }}
        </div>
      </div>
      <div class="controls">
        <label>Text<input v-model="text" maxlength="80" /></label
        ><label>Duration<input v-model.number="a" type="range" /></label
        ><button class="chip" @click="runKey++">Replay</button>
      </div></template
    >
    <template v-else-if="kind === 'gradient'"
      ><div class="tool-stage" :style="{ background: gradient }"></div>
      <div class="controls">
        <label>Start<input v-model="color" type="color" /></label
        ><label>End<input v-model="color2" type="color" /></label
        ><label>Angle<input v-model.number="a" type="range" /></label>
      </div>
      <div class="code-output">
        <code>{{ gradient }}</code
        ><button class="chip" @click="copy(gradient)">Copy CSS</button>
      </div></template
    >
    <template v-else-if="kind === 'shadow'"
      ><div class="tool-stage neutral-stage">
        <div class="shadow-sample" :style="{ boxShadow: shadow }">Preview</div>
      </div>
      <div class="controls">
        <label>Horizontal<input v-model.number="a" type="range" /></label
        ><label>Vertical<input v-model.number="b" type="range" /></label
        ><label>Blur<input v-model.number="c" type="range" /></label
        ><label>Spread<input v-model.number="d" type="range" max="40" /></label
        ><label>Color<input v-model="color" type="color" /></label>
      </div>
      <div class="code-output">
        <code>box-shadow: {{ shadow }};</code
        ><button class="chip" @click="copy('box-shadow: ' + shadow + ';')">
          Copy CSS
        </button>
      </div></template
    >
    <template v-else-if="kind === 'palette'"
      ><div class="palette">
        <button
          v-for="p in palette"
          :key="p"
          :style="{
            background: p,
            color: luminance(p) > 0.4 ? '#111' : '#fff',
          }"
          @click="copy(p)"
        >
          {{ p }}
        </button>
      </div>
      <div class="controls">
        <button class="primary-button" @click="generate">
          Generate palette</button
        ><button class="chip" @click="copy(palette.join(', '))">
          Copy all
        </button>
      </div></template
    >
    <template v-else-if="kind === 'json'"
      ><label class="block"
        >JSON<textarea
          v-model="json"
          class="json-editor"
          rows="10"
          spellcheck="false"
        />
      </label>
      <div class="controls">
        <button class="primary-button" @click="format(false)">Format</button
        ><button class="chip" @click="format(true)">Minify</button
        ><button class="chip" @click="copy(json)">Copy</button>
      </div>
      <p role="status">{{ jsonError }}</p></template
    >
    <template v-else-if="kind === 'responsive'"
      ><div class="responsive-stage">
        <div class="responsive-sample" :style="{ width: 280 + a * 7 + 'px' }">
          <header>Studio / <span>Menu</span></header>
          <div class="responsive-content">
            <h3>Design for every screen.</h3>
            <div class="mini-grid"><i v-for="n in 6" :key="n" /></div>
          </div>
        </div>
      </div>
      <div class="controls">
        <label
          >Width {{ 280 + a * 7 }}px<input
            v-model.number="a"
            type="range" /></label
        ><button class="chip" @click="a = 12">Phone</button
        ><button class="chip" @click="a = 70">Tablet</button
        ><button class="chip" @click="a = 100">Desktop</button>
      </div></template
    >
    <template v-else-if="kind === 'grid'"
      ><div
        class="grid-preview"
        :style="{
          gridTemplateColumns:
            'repeat(' + Math.max(1, Math.ceil(a / 20)) + ',1fr)',
          gap: b + 'px',
        }"
      >
        <i v-for="n in 10" :key="n">{{ n }}</i>
      </div>
      <div class="controls">
        <label
          >Columns {{ Math.max(1, Math.ceil(a / 20))
          }}<input v-model.number="a" type="range" /></label
        ><label
          >Gap {{ b }}px<input v-model.number="b" type="range" max="32"
        /></label>
      </div>
      <div class="code-output">
        <code>{{ gridCSS }}</code
        ><button class="chip" @click="copy(gridCSS)">Copy CSS</button>
      </div></template
    >
    <template v-else-if="kind === 'contrast'"
      ><div class="tool-stage" :style="{ color, background: color2 }">
        <div class="text-center">
          <h3>Readable by design.</h3>
          <p>Sample body text</p>
          <strong class="big-stat">{{ contrast }}:1</strong>
          <p>
            {{
              +contrast >= 7
                ? "AAA normal text"
                : +contrast >= 4.5
                  ? "AA normal text"
                  : +contrast >= 3
                    ? "AA large text only"
                    : "Below AA"
            }}
          </p>
        </div>
      </div>
      <div class="controls">
        <label>Foreground<input type="color" v-model="color" /></label
        ><label>Background<input type="color" v-model="color2" /></label
        ><button class="chip" @click="[color, color2] = [color2, color]">
          Swap colors
        </button>
      </div></template
    >
    <template v-else-if="kind === 'drag'"
      ><div class="board">
        <div
          v-for="(name, i) in ['To do', 'Doing', 'Done']"
          :key="name"
          @dragover.prevent
          @drop.prevent="drop(i)"
        >
          <h3>{{ name }}</h3>
          <div
            class="task"
            v-for="item in items.filter((x) => x.col === i)"
            :key="item.id"
            draggable="true"
            @dragstart="dragId = item.id"
          >
            <strong>{{ item.title }}</strong
            ><select
              :value="i"
              :aria-label="'Move ' + item.title"
              @change="drop(+$event.target.value, item.id)"
            >
              <option
                v-for="(n, j) in ['To do', 'Doing', 'Done']"
                :value="j"
                :key="n"
              >
                {{ n }}
              </option>
            </select>
          </div>
        </div>
      </div>
      <p class="muted">
        Drag a card or use its select menu to move it.
      </p></template
    >
    <template v-else-if="kind === 'dashboard'"
      ><div class="tool-row">
        <button
          v-for="p in ['Week', 'Month', 'Year']"
          :key="p"
          class="chip"
          :aria-pressed="period === p"
          @click="period = p"
        >
          {{ p }}
        </button>
      </div>
      <div class="chart-study">
        <p class="mono muted">Sample activity · {{ period }}</p>
        <div class="chart-bars">
          <div
            v-for="(value, i) in bars"
            :key="i"
            :style="{ height: value + '%' }"
            :title="String(value)"
          >
            <span>{{ value }}</span>
          </div>
        </div>
        <p class="muted">Illustrative data, not real analytics.</p>
      </div></template
    >
    <template v-else-if="kind === 'tabs'"
      ><div class="tool-stage">
        <div class="tab-study">
          <div class="tab-list">
            <button
              v-for="(name, i) in ['Overview', 'Activity', 'Settings']"
              :key="name"
              @click="tab = i"
              :aria-pressed="tab === i"
            >
              {{ name }}</button
            ><i :style="{ left: tab * 33.333 + '%' }" />
          </div>
          <Transition name="fade" mode="out-in"
            ><div class="tab-body" :key="tab">
              <h3>{{ ["Overview", "Activity", "Settings"][tab] }}</h3>
              <p>
                {{
                  [
                    "Your account summary.",
                    "Recent interactions appear here.",
                    "Adjust preferences for your interface.",
                  ][tab]
                }}
              </p>
            </div></Transition
          >
        </div>
      </div></template
    >
    <template v-else-if="kind === 'reaction'"
      ><button class="reaction" :class="phase" @click="reactionClick">
        {{
          phase === "idle"
            ? "Start test"
            : phase === "wait"
              ? "Wait for green…"
              : phase === "go"
                ? "Tap now!"
                : reaction !== null
                  ? reaction + " ms — try again"
                  : "Too early — try again"
        }}
      </button>
      <p class="muted" aria-live="polite">
        Best: {{ best === null ? "—" : best + " ms" }} {{ status }}
      </p></template
    >
    <template v-else-if="kind === 'typing'"
      ><div class="typing-phrase">
        <span
          v-for="(ch, i) in phrase"
          :key="i"
          :class="
            i < typing.length
              ? typing[i] === ch
                ? 'correct'
                : 'incorrect'
              : ''
          "
          >{{ ch }}</span
        >
      </div>
      <textarea
        v-model="typing"
        @input="typingInput"
        aria-label="Type the phrase"
        :maxlength="phrase.length"
        :disabled="typing === phrase"
        rows="3"
        placeholder="Start typing here…"
      />
      <div class="controls">
        <strong>{{ wpm }} WPM · {{ accuracy }}% accuracy</strong
        ><button class="chip" @click="resetTyping">Reset</button>
      </div></template
    >
    <template v-else-if="kind === 'stopwatch'"
      ><div class="tool-stage">
        <strong class="big-stat">{{ formatted }}</strong>
      </div>
      <div class="controls">
        <button class="primary-button" @click="stopwatch">
          {{ running ? "Pause" : "Start" }}</button
        ><button class="chip" :disabled="!running" @click="lap">Lap</button
        ><button class="chip" @click="resetWatch">Reset</button>
      </div>
      <ol class="laps">
        <li v-for="(l, i) in laps" :key="i">
          Lap {{ laps.length - i }} <strong>{{ l }}</strong>
        </li>
      </ol></template
    >
    <p class="muted text-sm" role="status" v-if="status && kind !== 'reaction'">
      {{ status }}
    </p>
  </div>
</template>
