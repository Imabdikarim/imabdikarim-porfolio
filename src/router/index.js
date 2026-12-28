import { createRouter, createWebHistory } from 'vue-router'
const router = createRouter({
 history: createWebHistory(import.meta.env.BASE_URL),
 routes:[
 {path:'/',name:'home',component:()=>import('../pages/HomePage.vue'),meta:{title:'Abdikarim'}},
 {path:'/lab',name:'lab',component:()=>import('../pages/LabPage.vue'),meta:{title:'Lab'}},
 {path:'/contact',name:'contact',component:()=>import('../pages/ContactPage.vue'),meta:{title:'Contact'}},
 {path:'/about',redirect:{path:'/',hash:'#about'}},{path:'/work',redirect:{path:'/',hash:'#work'}},{path:'/:pathMatch(.*)*',redirect:'/'}
 ],
 async scrollBehavior(to,from,saved){if(saved)return saved; if(to.hash && to.name==='home'){for(let i=0;i<45&&!document.getElementById(to.hash.slice(1));i++)await new Promise(r=>setTimeout(r,30));await new Promise(r=>setTimeout(r,180));const el=document.getElementById(to.hash.slice(1));if(!el)return {top:0};return {el,top:88,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'}}return {top:0}}
})
router.afterEach(to=>document.title=to.name==='home'?'Abdikarim — Portfolio':to.meta.title+' — Abdikarim')
export default router
