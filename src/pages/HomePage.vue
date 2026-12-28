<script setup>
import { computed, ref, nextTick, onMounted, onUnmounted } from "vue";
import { RouterLink } from "vue-router";
import {
  ArrowDown,
  ArrowUpRight,
  ArrowRight,
  Layers,
  Smartphone,
  Database,
  MousePointer2,
  Check,
} from "@lucide/vue";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { projects, projectsState } from "../data/projects";
import { profile } from "../data/profile";
import portrait from "../assets/me.jpg";
gsap.registerPlugin(ScrollTrigger);
const root = ref(),
  dialog = ref(),
  selected = ref(null),
  filter = ref("All"),
  search = ref(""),
  step = ref(0),
  component = ref("Button"),
  toggle = ref(false),
  range = ref(65);
const filtered = computed(() =>
  projects.filter(
    (p) =>
      (filter.value === "All" ||
        (filter.value === "Mobile"
          ? /mobile/i.test(p.category)
          : !/mobile/i.test(p.category))) &&
      [p.title, p.category, ...(p.stack || [])]
        .join(" ")
        .toLowerCase()
        .includes(search.value.toLowerCase()),
  ),
);
const services = [
  {
    icon: Layers,
    title: "Web interfaces",
    text: "Responsive sites, dashboards and component systems.",
  },
  {
    icon: Smartphone,
    title: "Mobile experiences",
    text: "Cross-platform interfaces with React Native.",
  },
  {
    icon: Database,
    title: "Backend development",
    text: "Laravel APIs, databases, admin panels and uploads.",
  },
  {
    icon: MousePointer2,
    title: "Interaction & motion",
    text: "Transitions, feedback and small details that make interfaces feel right.",
  },
];
const process = [
  [
    "Understand",
    "Start with the problem, the people using the product and the constraints.",
  ],
  [
    "Map the interface",
    "Work out the layout, navigation and states before adding visual polish.",
  ],
  [
    "Build in components",
    "Create reusable patterns, wire up data and keep the implementation readable.",
  ],
  [
    "Refine",
    "Check mobile layouts, keyboard navigation, loading and error states.",
  ],
];
const skills = [...profile.skills.frontend, "Laravel", ...profile.skills.tools];
const values = [
  ["Clarity first", "A good interface makes the next step obvious."],
  [
    "Motion with purpose",
    "Animation should explain change, not get in the way.",
  ],
  [
    "Details matter",
    "Empty states, loading, keyboard focus and the small-screen experience deserve attention.",
  ],
];
import vuejsLogo from "devicon/icons/vuejs/vuejs-original.svg";
import javascriptLogo from "devicon/icons/javascript/javascript-original.svg";
import typescriptLogo from "devicon/icons/typescript/typescript-original.svg";
import html5Logo from "devicon/icons/html5/html5-original.svg";
import css3Logo from "devicon/icons/css3/css3-original.svg";
import tailwindcssLogo from "devicon/icons/tailwindcss/tailwindcss-original.svg";
import reactLogo from "devicon/icons/react/react-original.svg";
import laravelLogo from "devicon/icons/laravel/laravel-original.svg";
import phpLogo from "devicon/icons/php/php-original.svg";
import gitLogo from "devicon/icons/git/git-original.svg";
import githubLogo from "devicon/icons/github/github-original.svg";
import axiosLogo from "devicon/icons/axios/axios-plain.svg";
import vitejsLogo from "devicon/icons/vitejs/vitejs-original.svg";
const logos = {
  "Vue.js": vuejsLogo,
  JavaScript: javascriptLogo,
  TypeScript: typescriptLogo,
  HTML5: html5Logo,
  CSS3: css3Logo,
  "Tailwind CSS": tailwindcssLogo,
  React: reactLogo,
  "React Native": reactLogo,
  Laravel: laravelLogo,
  PHP: phpLogo,
  Git: gitLogo,
  GitHub: githubLogo,
  Axios: axiosLogo,
  Vite: vitejsLogo,
};
const groups = [
  [
    "Frontend",
    [
      "Vue.js",
      "React",
      "React Native",
      "TypeScript",
      "JavaScript",
      "Tailwind CSS",
      "HTML5",
      "CSS3",
    ],
  ],
  ["Backend", ["Laravel", "PHP", "REST APIs"]],
  ["Tools", ["Git", "GitHub", "Vite", "Axios"]],
];
const hops = [
  ["Screen", "You click a button in Vue."],
  ["API", "Axios sends the request to a REST endpoint."],
  ["Laravel", "The request is checked and the logic runs."],
  ["Database", "The data is saved, and a reply heads back to the screen."],
];
const hop = ref(0);
let hopTimer;
function send() {
  clearInterval(hopTimer);
  hop.value = 0;
  hopTimer = setInterval(() => {
    if (hop.value === 3) clearInterval(hopTimer);
    else hop.value++;
  }, 900);
}
onUnmounted(() => clearInterval(hopTimer));
const labApps = [
  ["📋", "Task board"],
  ["💸", "Expense tracker"],
  ["🛒", "Point of sale"],
  ["⏱️", "Focus timer"],
  ["🔐", "Password maker"],
  ["💻", "Code playground"],
  ["🎨", "Paint studio"],
  ["🎹", "Synth piano"],
  ["🧠", "Memory match"],
  ["🐍", "Snake"],
];
let ctx, resizeObserver, refreshTimer;
onMounted(() => {
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
    ctx = gsap.context(() => {
      gsap.from(".hero-reveal", {
        y: 24,
        opacity: 0,
        duration: 0.85,
        stagger: 0.12,
        ease: "power3.out",
      });
      gsap.utils
        .toArray(".reveal")
        .forEach((el) =>
          gsap.from(el, {
            y: 26,
            opacity: 0,
            duration: 0.7,
            ease: "power2.out",
            scrollTrigger: { trigger: el, start: "top 92%", once: true },
          }),
        );
    }, root.value);
    resizeObserver = new ResizeObserver(() => {
      clearTimeout(refreshTimer);
      refreshTimer = setTimeout(() => ScrollTrigger.refresh(), 80);
    });
    resizeObserver.observe(root.value);
  }
});
onUnmounted(() => {
  resizeObserver?.disconnect();
  clearTimeout(refreshTimer);
  ctx?.revert();
});
async function show(p) {
  selected.value = p;
  await nextTick();
  dialog.value.showModal();
}
</script>
<template>
  <div ref="root">
    <section class="hero">
      <div class="hero-grid" aria-hidden="true"></div>
      <div class="wrap hero-layout">
        <div class="hero-copy">
          <p class="mono muted hero-reveal">Abdikarim</p>
          <h1 class="hero-reveal">
            I build interfaces<br />that <em>move.</em>
          </h1>
          <p class="hero-description hero-reveal">
            Full stack developer. Vue on the front, Laravel on the back.
          </p>
          <div class="hero-reveal flex flex-wrap gap-3">
            <a class="primary-button" href="#work"
              >Explore work <ArrowDown :size="19" /></a
            ><RouterLink class="secondary-button" to="/lab"
              >Enter the lab <ArrowUpRight :size="18"
            /></RouterLink>
          </div>
        </div> 
      </div> 
    </section>
    <div class="ticker" aria-label="Technologies">
      <div class="ticker-track">
        <span
          v-for="(s, i) in [...skills, ...skills]"
          :key="i"
          :aria-hidden="i >= skills.length"
          >{{ s }} <b>✳</b></span
        >
      </div>
    </div>
    <section id="work" class="wrap section">
      <div class="section-title reveal">
        <div>
          <p class="mono muted">Selected work</p>
          <h2>Things I’ve built.</h2>
        </div>
        <p>Web, dashboards and mobile interfaces.</p>
      </div>
      <div class="filters">
        <div class="flex gap-2 flex-wrap">
          <button
            v-for="f in ['All', 'Web', 'Mobile']"
            :key="f"
            class="chip"
            :aria-pressed="filter === f"
            @click="filter = f"
          >
            {{ f }}
          </button>
        </div>
        <input
          class="search-inline"
          v-model="search"
          placeholder="Search projects"
          aria-label="Search projects"
        />
      </div>
      <p class="muted text-sm mb-4" aria-live="polite">
        {{ filtered.length }} projects
        <span v-if="projectsState.loading"> · Updating</span>
      </p>
      <div class="work-grid">
        <article v-for="p in filtered" :key="p.id" class="work-item">
          <button
            class="project-preview"
            @click="show(p)"
            :aria-label="'View ' + p.title"
          >
            <img
              v-if="p.image"
              :src="p.image"
              :alt="p.title + ' preview'"
              loading="lazy"
            />
            <div v-else class="art" :class="'art-' + p.preview">
              <span
                v-if="!['landing', 'dashboard', 'mobile'].includes(p.preview)"
                >{{ p.title }}</span
              >
            </div>
            <span
              v-if="
                !p.image &&
                ['landing', 'dashboard', 'mobile'].includes(p.preview)
              "
              class="preview-label"
              >Illustrative preview</span
            ><span class="project-arrow"><ArrowUpRight :size="24" /></span>
          </button>
          <div class="project-info">
            <div>
              <h3>{{ p.title }}</h3>
              <p class="muted">{{ p.category }}</p>
            </div>
            <button class="text-link" @click="show(p)">Details ↗</button>
          </div>
          <div class="flex gap-2 flex-wrap">
            <span v-for="s in p.stack" :key="s" class="small-tag">{{ s }}</span>
          </div>
        </article>
      </div>
      <p v-if="!filtered.length" class="muted">
        No projects match your search.
      </p>
    </section>
    <section id="about" class="about wrap section">
      <div class="intro reveal">
        <img :src="portrait" alt="Abdikarim" width="220" height="220" />
        <div>
          <h2>About me</h2>
          <p>
            I’m Abdikarim, a full stack developer from Somalia. I build the
            interface with Vue and the backend with Laravel, and I work at Yiksi
            Ltd.
          </p>
          <p>
            I like making things that are clear to use and that keep working
            when real people use them.
          </p>
        </div>
      </div>
      <div id="toolkit" class="stack">
        <h3>What I work with</h3>
        <div v-for="g in groups" :key="g[0]" class="group reveal">
          <h4>{{ g[0] }}</h4>
          <ul>
            <li v-for="(n, i) in g[1]" :key="n" :style="{ '--d': i }">
              <span class="logo"
                ><img
                  v-if="logos[n]"
                  :src="logos[n]"
                  alt=""
                  loading="lazy" /><Database v-else :size="34" /></span
              >{{ n }}
            </li>
          </ul>
        </div>
      </div>
      <div class="trace reveal">
        <div class="trace-top">
          <h3>Follow a request through my stack</h3>
          <button class="primary-button" @click="send">Send request</button>
        </div>
        <ol :style="{ '--p': hop }">
          <li v-for="(h, i) in hops" :key="h[0]" :class="{ on: i <= hop }">
            <button @click="hop = i">{{ h[0] }}</button>
          </li>
        </ol>
        <p aria-live="polite">{{ hops[hop][1] }}</p>
      </div>
    </section>
    <section id="services" class="wrap section">
      <div class="section-title reveal">
        <div>
          <p class="mono muted">What I build</p>
          <h2>Across the interface.</h2>
        </div>
      </div>
      <div class="service-grid">
        <article v-for="s in services" :key="s.title" class="service reveal">
          <component :is="s.icon" :size="30" />
          <h3>{{ s.title }}</h3>
          <p class="muted">{{ s.text }}</p>
        </article>
      </div>
    </section>
    <section id="process" class="wrap section">
      <div class="section-title reveal">
        <div><h2>How I work</h2></div>
        <p>Four steps, from the first conversation to a finished product.</p>
      </div>
      <ol class="steps">
        <li v-for="(p, i) in process" :key="p[0]" class="reveal">
          <b>{{ i + 1 }}</b>
          <h3>{{ p[0] }}</h3>
          <p class="muted">{{ p[1] }}</p>
        </li>
      </ol>
    </section>

    <section class="wrap section">
      <div class="section-title reveal">
        <div>
          <p class="mono muted">Principles</p>
          <h2>What I care about.</h2>
        </div>
      </div>
      <div class="three-grid">
        <article v-for="v in values" :key="v[0]" class="reveal value">
          <h3>{{ v[0] }}</h3>
          <p class="muted">{{ v[1] }}</p>
        </article>
      </div>
    </section>
    <section class="showcase" aria-labelledby="show-title">
      <div class="wrap show-head">
        <h2 id="show-title">Ten apps.<br />All live. Go play.</h2>
        <p>
          Play a piano with your keyboard, beat the snake, ring up a shop order
          or paint something. Pick a card.
        </p>
      </div>
      <div class="scene">
        <div class="ring">
          <RouterLink
            v-for="(a, i) in labApps"
            :key="a[1]"
            class="face"
            :style="{ '--i': i }"
            :to="{ path: '/lab', query: { app: i } }"
            ><span>{{ a[0] }}</span
            ><strong>{{ a[1] }}</strong
            ><small>Open ↗</small></RouterLink
          >
        </div>
      </div>
      <RouterLink class="primary-button" to="/lab"
        >Enter the lab <ArrowUpRight :size="20"
      /></RouterLink>
    </section>
    <section class="wrap section contact-cta">
      <h2>Have something<br />to talk about?</h2>
      <RouterLink class="primary-button" to="/contact"
        >Get in touch <ArrowUpRight :size="20"
      /></RouterLink>
    </section>
    <dialog
      ref="dialog"
      class="dialog project-dialog"
      aria-label="Project details"
    >
      <template v-if="selected"
        ><button
          class="dialog-close icon-button"
          @click="dialog.close()"
          aria-label="Close project"
        >
          ×
        </button>
        <p class="mono muted">{{ selected.category }}</p>
        <h2>{{ selected.title }}</h2>
        <p class="muted my-4">{{ selected.description }}</p>
        <div class="flex gap-2 flex-wrap mb-6">
          <span class="small-tag" v-for="s in selected.stack" :key="s">{{
            s
          }}</span>
        </div>
        <a
          v-if="selected.liveUrl"
          class="primary-button"
          :href="selected.liveUrl"
          target="_blank"
          rel="noopener noreferrer"
          >Live project <ArrowUpRight :size="18"
        /></a>
        <p v-else class="muted">No public demo linked.</p></template
      >
    </dialog>
  </div>
</template>

<style scoped>
.intro {
  display: flex;
  flex-wrap: wrap;
  gap: 48px;
  align-items: center;
}
.intro > img {
  width: 220px;
  height: 220px;
  object-fit: cover;
  border-radius: 36px;
}
.intro > div {
  flex: 1 1 340px;
  font-size: 20px;
  max-width: 720px;
}
.intro p {
  margin-top: 18px;
}
.stack {
  margin-top: 80px;
}
.stack h3,
.trace h3 {
  font-size: 32px;
}
.group {
  margin-top: 36px;
}
.group h4 {
  margin: 0 0 14px;
  color: var(--accent);
  font-size: 18px;
}
.group ul {
  list-style: none;
  margin: 0;
  padding: 0;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
  gap: 14px;
}
.group li {
  display: grid;
  justify-items: center;
  gap: 14px;
  padding: 26px 10px;
  border-radius: 24px;
  border: 1px solid var(--line);
  background: color-mix(in srgb, var(--card) 60%, transparent);
  backdrop-filter: blur(16px);
  font-weight: 600;
  transition:
    translate 0.25s,
    border-color 0.25s,
    box-shadow 0.25s;
}
.group li:hover {
  translate: 0 -8px;
  border-color: var(--accent);
  box-shadow: 0 18px 40px color-mix(in srgb, var(--accent) 28%, transparent);
}
.logo {
  display: grid;
  place-items: center;
  width: 68px;
  height: 68px;
  border-radius: 20px;
  background: #fff;
  color: #08744c;
}
.logo img {
  width: 42px;
  height: 42px;
}
.trace {
  margin-top: 72px;
  padding: 36px;
  border-radius: 32px;
  border: 1px solid var(--line);
  background: linear-gradient(
    135deg,
    color-mix(in srgb, var(--accent) 14%, var(--card)),
    var(--card)
  );
}
.trace-top {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 18px;
  align-items: center;
}
.trace ol {
  position: relative;
  list-style: none;
  padding: 0;
  margin: 44px 0 24px;
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  text-align: center;
}
.trace ol::before,
.trace ol::after {
  content: "";
  position: absolute;
  left: 12.5%;
  top: 9px;
  height: 3px;
  background: var(--line);
  width: 75%;
}
.trace ol::after {
  background: var(--accent);
  width: calc(var(--p) * 25%);
  transition: width 0.8s;
}
.trace li::before {
  content: "";
  display: block;
  position: relative;
  z-index: 1;
  width: 21px;
  height: 21px;
  margin: 0 auto 12px;
  border-radius: 50%;
  background: var(--card);
  border: 3px solid var(--line);
}
.trace li.on::before {
  background: var(--accent);
  border-color: var(--accent);
  box-shadow: 0 0 20px var(--accent);
}
.trace li button {
  background: none;
  border: 0;
  color: inherit;
  font-weight: 700;
}
.steps {
  list-style: none;
  margin: 0;
  padding: 0;
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 18px;
}
.steps li {
  padding: 30px;
  border-radius: 28px;
  border: 1px solid var(--line);
  background: var(--card);
}
.steps b {
  display: block;
  font-size: 72px;
  line-height: 1;
  color: var(--accent);
  margin-bottom: 28px;
}
.steps h3 {
  margin-bottom: 12px;
}
@media (max-width: 600px) {
  .trace {
    padding: 22px;
  }
  .trace li button {
    font-size: 13px;
    padding: 0;
  }
}
@media (prefers-reduced-motion: reduce) {
  .group li,
  .trace ol::after {
    transition: none;
  }
}
.showcase {
  overflow: hidden;
  text-align: center;
  padding: 100px 0;
  background: radial-gradient(
    60% 50% at 50% 60%,
    color-mix(in srgb, var(--accent) 24%, transparent),
    transparent
  );
}
.show-head p {
  margin: 20px auto 0;
  max-width: 520px;
  font-size: 19px;
}
.scene {
  height: 380px;
  perspective: 1100px;
  display: grid;
  place-items: center;
}
.ring {
  position: relative;
  width: 180px;
  height: 230px;
  transform-style: preserve-3d;
  animation: orbit 32s linear infinite;
}
.scene:hover .ring,
.scene:focus-within .ring {
  animation-play-state: paused;
}
.face {
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  gap: 14px;
  border-radius: 26px;
  border: 1px solid color-mix(in srgb, var(--ink) 22%, transparent);
  background: linear-gradient(
    145deg,
    color-mix(in srgb, var(--accent) 22%, var(--card)),
    var(--card)
  );
  transform: rotateY(calc(var(--i) * 36deg)) translateZ(320px);
  backface-visibility: hidden;
  box-shadow: inset 0 1px 0 #ffffff40;
}
.face span {
  font-size: 58px;
}
.face:hover {
  border-color: var(--accent);
  box-shadow: 0 0 44px var(--accent);
}
@keyframes orbit {
  from {
    transform: translateZ(-320px) rotateY(0);
  }
  to {
    transform: translateZ(-320px) rotateY(-360deg);
  }
}
@media (max-width: 600px) {
  .scene {
    height: 300px;
    perspective: 800px;
  }
  .ring {
    width: 130px;
    height: 170px;
  }
  .face {
    transform: rotateY(calc(var(--i) * 36deg)) translateZ(230px);
  }
  .face span {
    font-size: 40px;
  }
  @keyframes orbit {
    from {
      transform: translateZ(-230px) rotateY(0);
    }
    to {
      transform: translateZ(-230px) rotateY(-360deg);
    }
  }
}
@media (prefers-reduced-motion: reduce) {
  .scene {
    height: auto;
    padding: 32px 20px;
  }
  .ring {
    animation: none;
    width: 100%;
    height: auto;
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 12px;
  }
  .face {
    position: static;
    transform: none;
    width: 150px;
    height: 170px;
  }
}
</style>
