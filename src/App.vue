<script setup>
import {ref,computed,onMounted,onUnmounted} from 'vue'
import {useRouter,RouterLink,RouterView} from 'vue-router'
import {ArrowUpRight,ArrowUp,Sun,Moon,Search,X,Menu} from '@lucide/vue'
import {useTheme} from './composables/useTheme'
import {profile} from './data/profile'
const {theme,setTheme}=useTheme(), router=useRouter(), dialog=ref(),query=ref(''),mobile=ref(false),progress=ref(0)
const entries=[['Home','/'],['Selected work','/#work'],['About','/#about'],['What I build','/#services'],['How I work','/#process'],['Toolkit','/#toolkit'],['Lab','/lab'],['Contact','/contact']]
const matches=computed(()=>entries.filter(e=>e[0].toLowerCase().includes(query.value.toLowerCase())))
function openSearch(){query.value='';dialog.value.showModal()}
function jump(path){dialog.value.close();mobile.value=false;router.push(path)}
function key(e){if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openSearch()}}
function scroll(){const h=document.documentElement.scrollHeight-innerHeight;progress.value=h>0?scrollY/h:0}
function top(){window.scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'})}
function glow(e){const el=e.target.closest?.('.work-item,.service');if(!el)return;const t=el.querySelector('.project-preview')||el,r=t.getBoundingClientRect();t.style.setProperty('--mx',e.clientX-r.left+'px');t.style.setProperty('--my',e.clientY-r.top+'px')}
onMounted(()=>{addEventListener('pointermove',glow,{passive:true});addEventListener('keydown',key);addEventListener('scroll',scroll,{passive:true});scroll()})
onUnmounted(()=>{removeEventListener('pointermove',glow);removeEventListener('keydown',key);removeEventListener('scroll',scroll)})
router.afterEach(()=>{mobile.value=false;progress.value=0})
</script>
<template>
<a class="skip-link" href="#main-content">Skip to content</a>
<header class="site-header"><div class="progress" :style="{transform:'scaleX('+progress+')'}"></div><div class="wrap nav-row">
<RouterLink class="wordmark" to="/">abdikarim<span>.</span></RouterLink>
<nav :class="{open:mobile}" aria-label="Main navigation"><RouterLink to="/">Home</RouterLink><RouterLink to="/lab">Lab</RouterLink><RouterLink to="/contact">Contact</RouterLink></nav>
<div class="flex items-center gap-2"><button class="icon-button search-button" @click="openSearch" aria-label="Search pages"><Search :size="18"/><span class="desktop-only">⌘ K</span></button><button class="icon-button" @click="setTheme(theme==='dark'?'light':'dark')" :aria-label="theme==='dark'?'Switch to light mode':'Switch to dark mode'"><Sun v-if="theme==='dark'" :size="19"/><Moon v-else :size="19"/></button><button class="icon-button mobile-menu" @click="mobile=!mobile" :aria-expanded="mobile" aria-label="Toggle navigation"><Menu :size="20"/></button></div>
</div></header>
<main id="main-content" tabindex="-1"><RouterView v-slot="{Component}"><Transition name="page" mode="out-in"><component :is="Component"/></Transition></RouterView></main>
<footer class="site-footer"><div class="wrap"><div class="footer-main"><RouterLink class="wordmark" to="/">abdikarim<span>.</span></RouterLink><div class="flex gap-5 flex-wrap"><RouterLink to="/lab">Lab</RouterLink><RouterLink to="/contact">Contact</RouterLink><a :href="profile.github" target="_blank" rel="noopener noreferrer">GitHub ↗</a></div><button class="icon-button" @click="top" aria-label="Back to top"><ArrowUp :size="20"/></button></div><div class="footer-bottom"><span>© {{new Date().getFullYear()}} Abdikarim</span><span>Built with Vue.</span></div></div></footer>
<dialog ref="dialog" class="dialog search-dialog" aria-label="Search portfolio"><div class="flex items-center gap-3"><Search :size="20"/><input autofocus v-model="query" placeholder="Find a section…" aria-label="Search sections" @keydown.enter="matches[0]&&jump(matches[0][1])"/><button class="icon-button" aria-label="Close search" @click="dialog.close()"><X :size="18"/></button></div><div class="search-results"><button v-for="entry in matches" :key="entry[1]" @click="jump(entry[1])">{{entry[0]}} <ArrowUpRight :size="16"/></button><p v-if="!matches.length" class="muted">No matching sections.</p></div></dialog>
</template>
