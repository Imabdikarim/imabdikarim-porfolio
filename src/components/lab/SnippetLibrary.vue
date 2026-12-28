<script setup>
import {ref,computed} from 'vue'
const snippets=[
{title:'Vue reactive counter',category:'Vue',code:'import { ref, computed } from "vue";\n\nconst count = ref(0);\nconst doubled = computed(() => count.value * 2);\nconst increment = () => count.value++;'},
{title:'Responsive CSS grid',category:'CSS',code:'.grid {\n  display: grid;\n  grid-template-columns: repeat(auto-fit, minmax(min(100%, 240px), 1fr));\n  gap: 1rem;\n}'},
{title:'Fetch with errors',category:'JavaScript',code:'async function getJSON(url, signal) {\n  const response = await fetch(url, { signal });\n  if (!response.ok) throw new Error("HTTP " + response.status);\n  return response.json();\n}'},
{title:'Reduced motion',category:'CSS',code:'@media (prefers-reduced-motion: reduce) {\n  .decorative-animation { animation: none; }\n  html { scroll-behavior: auto; }\n}'},
{title:'Laravel validated input',category:'Laravel',code:'$data = $request->validate([\n    "title" => ["required", "string", "max:120"],\n    "description" => ["nullable", "string"],\n]);\nreturn Project::create($data);'},
{title:'Debounce a callback',category:'JavaScript',code:'function debounce(fn, delay = 250) {\n  let timer;\n  return (...args) => {\n    clearTimeout(timer);\n    timer = setTimeout(() => fn(...args), delay);\n  };\n}'},
{title:'Vue cleanup on unmount',category:'Vue',code:'import { onMounted, onUnmounted } from "vue";\nconst handleResize = () => console.log(innerWidth);\nonMounted(() => addEventListener("resize", handleResize));\nonUnmounted(() => removeEventListener("resize", handleResize));'},
{title:'Laravel paginated JSON',category:'Laravel',code:'return Project::query()\n    ->latest()\n    ->paginate(12);'}
]
const query=ref(''),category=ref('All'),copied=ref('')
const shown=computed(()=>snippets.filter(s=>(category.value==='All'||s.category===category.value)&&(s.title+' '+s.code).toLowerCase().includes(query.value.toLowerCase())))
async function copy(s){try{await navigator.clipboard.writeText(s.code);copied.value=s.title}catch{copied.value='Clipboard unavailable'}}
</script>
<template><section class="section pb-0"><div class="section-title"><div><p class="mono muted">Reference</p><h2>Code snippets.</h2></div><p>Small, reusable patterns to keep close at hand. Laravel examples are illustrative, not executed here.</p></div><div class="filters"><div class="flex flex-wrap gap-2"><button v-for="c in ['All','Vue','CSS','JavaScript','Laravel']" :key="c" class="chip" :aria-pressed="category===c" @click="category=c">{{c}}</button></div><input v-model="query" placeholder="Search snippets" aria-label="Search snippets"/></div><div class="snippet-grid"><article v-for="s in shown" :key="s.title" class="snippet"><div class="flex justify-between items-start gap-3"><div><p class="mono muted">{{s.category}}</p><h3>{{s.title}}</h3></div><button class="chip" @click="copy(s)">{{copied===s.title?'Copied':'Copy'}}</button></div><pre><code>{{s.code}}</code></pre></article></div><p v-if="!shown.length" class="muted">No matching snippets.</p><p class="muted" role="status" v-if="copied==='Clipboard unavailable'">{{copied}}</p></section></template>
