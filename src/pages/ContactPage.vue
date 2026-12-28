<script setup>
import { ref, computed } from "vue";
import {
  ArrowUpRight,
  ArrowRight,
  ArrowLeft,
  Copy,
  Check,
  Mail,
} from "@lucide/vue";
import { profile } from "../data/profile";
const form = ref({
    name: "",
    email: "",
    topic: "General inquiry",
    budget: "Not specified",
    timeline: "Flexible",
    message: "",
  }),
  step = ref(1),
  copied = ref(false),
  error = ref("");
const body = computed(() =>
  [
    "Name: " + form.value.name,
    "Email: " + form.value.email,
    "Topic: " + form.value.topic,
    "Budget: " + form.value.budget,
    "Timeline: " + form.value.timeline,
    "",
    form.value.message,
  ].join("\n"),
);
function advance() {
  step.value = 2;
}
function prepare() {
  location.href =
    "mailto:" +
    profile.email +
    "?subject=" +
    encodeURIComponent(form.value.topic + " — " + form.value.name) +
    "&body=" +
    encodeURIComponent(body.value);
}
async function copy(value) {
  try {
    await navigator.clipboard.writeText(value);
    copied.value = true;
    setTimeout(() => (copied.value = false), 1800);
  } catch {
    error.value = "Clipboard unavailable. Select and copy the text manually.";
  }
}
</script>
<template>
  <div class="wrap section">
    <div class="page-intro">
      <p class="mono muted">Contact</p>
      <h1>Let’s talk.</h1>
      <p class="hero-description">
        Questions, feedback or just a hello. My inbox is open.
      </p>
    </div>
    <div class="contact-layout">
      <aside>
        <div class="contact-detail">
          <Mail :size="24" />
          <h3>Email</h3>
          <a :href="'mailto:' + profile.email">{{ profile.email }}</a
          ><button class="text-link mt-3" @click="copy(profile.email)">
            <Copy :size="16" /> Copy address
          </button>
        </div>
        <div class="contact-detail">
          <h3>GitHub</h3>
          <a
            class="text-link"
            :href="profile.github"
            target="_blank"
            rel="noopener noreferrer"
            >AbdikarimDev <ArrowUpRight :size="18"
          /></a>
        </div>
      </aside>
      <div class="form-panel">
        <div class="flex justify-between items-center gap-3 mb-6">
          <h2>Write a message</h2>
          <span class="mono muted">Step {{ step }} of 2</span>
        </div>
        <div class="step-progress">
          <i :style="{ width: step * 50 + '%' }" />
        </div>
        <form v-if="step === 1" @submit.prevent="advance">
          <label
            >Your name<input
              required
              v-model.trim="form.name"
              autocomplete="name"
              maxlength="100" /></label
          ><label
            >Email address<input
              required
              type="email"
              v-model.trim="form.email"
              autocomplete="email" /></label
          ><label
            >Topic<select v-model="form.topic">
              <option>General inquiry</option>
              <option>Project discussion</option>
              <option>Technical question</option>
              <option>Feedback</option>
              <option>Other</option>
            </select></label
          >
          <div class="two-grid">
            <label
              >Budget (optional)<select v-model="form.budget">
                <option>Not specified</option>
                <option>Under $500</option>
                <option>$500–$2,000</option>
                <option>Over $2,000</option>
              </select></label
            ><label
              >Timeline (optional)<select v-model="form.timeline">
                <option>Flexible</option>
                <option>Within 2 weeks</option>
                <option>Within a month</option>
                <option>Later</option>
              </select></label
            >
          </div>
          <label
            >Message<textarea
              required
              v-model.trim="form.message"
              rows="6"
              maxlength="3000"
              placeholder="What’s on your mind?"
            ></textarea
            ><small class="muted"
              >{{ form.message.length }} / 3000</small
            ></label
          ><button class="primary-button" type="submit">
            Review message <ArrowRight :size="18" />
          </button>
        </form>
        <div v-else>
          <pre class="message-review">{{ body }}</pre>
          <p class="muted my-4">
            This opens your email app with the draft. Nothing is sent
            automatically.
          </p>
          <div class="flex flex-wrap gap-2">
            <button class="secondary-button" @click="step = 1">
              <ArrowLeft :size="18" /> Edit</button
            ><button class="primary-button" @click="prepare">
              Open email <ArrowUpRight :size="18" /></button
            ><button class="secondary-button" @click="copy(body)">
              Copy draft
            </button>
          </div>
        </div>
        <p class="muted mt-4" role="status">
          {{ copied ? "Copied to clipboard." : error }}
        </p>
      </div>
    </div>
    <div class="section faq">
      <h2>Questions</h2>
      <details>
        <summary>What do you work with?</summary>
        <p>Vue, Tailwind CSS, Laravel, React and React Native.</p>
      </details>
      <details>
        <summary>Can you build frontend and backend?</summary>
        <p>
          Yes. I build Laravel backends for my projects as well as responsive
          interfaces.
        </p>
      </details>
      <details>
        <summary>Can I get in touch without a project?</summary>
        <p>
          Of course. Feedback, technical questions and introductions are
          welcome.
        </p>
      </details>
    </div>
  </div>
</template>
