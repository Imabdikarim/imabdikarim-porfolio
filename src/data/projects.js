import { reactive } from "vue";

// Where the public API lives.
// Local: the site and the API share one server, so a relative address works.
// Later, if the API moves to another domain, put its full address here.
const API_URL =
  import.meta.env.VITE_PROJECTS_API_URL ||
  "https://abdikarim.wasmer.app/api/projects";

// Fallback shown if the API is unreachable (same data you had before).
const fallback = [
  {
    id: "nexcent",
    title: "Nexcent",
    category: "Landing page",
    description: "A responsive landing page built with HTML and Tailwind CSS.",
    stack: ["HTML", "Tailwind CSS"],
    liveUrl: "https://nexcent12.vercel.app/",
    image: null,
    preview: "landing",
  },
  {
    id: "novapos",
    title: "NovaPOS",
    category: "Web dashboard",
    description: "A point-of-sale dashboard built with Vue and Firebase.",
    stack: ["Vue.js", "Firebase"],
    liveUrl: "https://calculation-proj.vercel.app/",
    image: null,
    preview: "dashboard",
  },
  {
    id: "fresh-bowl",
    title: "Fresh Bowl",
    category: "Mobile UI",
    description: "A mobile interface project built with React Native.",
    stack: ["React Native"],
    liveUrl: null,
    image: null,
    preview: "mobile",
  },
];

// Same name and shape your page already imports: an array of projects.
export const projects = reactive([...fallback]);

// Extra info the page can use if it wants (optional).
export const projectsState = reactive({ loading: true, error: false });

export async function loadProjects() {
  projectsState.loading = true;
  projectsState.error = false;

  try {
    const response = await fetch(API_URL, {
      headers: { Accept: "application/json" },
      signal: AbortSignal.timeout(8000),
    });

    if (!response.ok) throw new Error(`Request failed: ${response.status}`);

    const payload = await response.json();
    const data = Array.isArray(payload) ? payload : payload.data;
    if (!Array.isArray(data) || !data.length)
      throw new Error("No projects returned");

    // Replace the array contents in place so Vue updates the cards.
    const normalized = data
      .filter((p) => p && p.title)
      .map((p, i) => ({
        ...p,
        id: p.id ?? i,
        title: String(p.title),
        category: String(p.category || "Project"),
        stack: Array.isArray(p.stack) ? p.stack.map(String) : [],
        liveUrl: safeUrl(p.liveUrl || p.live_url),
        image: safeUrl(p.image || p.image_url),
      }));
    if (!normalized.length) throw new Error("No valid projects returned");
    projects.splice(0, projects.length, ...normalized);
  } catch (error) {
    // Keep the fallback projects on screen.
    projectsState.error = true;
    console.error("Could not load projects from the API:", error);
  } finally {
    projectsState.loading = false;
  }
}

function safeUrl(value) {
  try {
    const u = new URL(value, location.origin);
    return ["https:", "http:"].includes(u.protocol) && value ? u.href : null;
  } catch {
    return null;
  }
}

// Start loading as soon as this file is first imported.
loadProjects();
