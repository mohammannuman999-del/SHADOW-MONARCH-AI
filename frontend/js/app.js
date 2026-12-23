const workspace = document.querySelector(".workspace");
const navButtons = document.querySelectorAll(".nav");

const agents = {
  AIRA: "Thumbnail Director",
  KAEL: "Video Director",
  RAVEN: "Publishing Manager",
  ZYRON: "Chief Analyst"
};

const pages = {
  home: ["MONARCH COMMAND CENTER", "Your AI management system."],
  agents: ["ELITE AI AGENTS", "Manage your four specialist agents."],
  chat: ["MONARCH AI", "Master Brain integration pending."],
  video: ["VIDEO STUDIO", "Plan video production tasks."],
  thumbnail: ["THUMBNAIL STUDIO", "Create thumbnail tasks for AIRA."],
  publishing: ["PUBLISHING CENTER", "Prepare content for owner approval."],
  analytics: ["ANALYTICS CENTER", "Review connected platform data."],
  reports: ["WEEKLY REPORTS", "Review team activity."],
  settings: ["SYSTEM SETTINGS", "Configure your workspace."]
};

async function api(path, options = {}) {
  const response = await fetch(path, {
    headers: {"Content-Type": "application/json"},
    ...options
  });

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.error || "API request failed");
  }

  return data;
}

function escapeHTML(value) {
  return String(value).replace(/[&<>"']/g, char => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;"
  })[char]);
}

function taskForm() {
  return `
    <h3>CREATE NEW TASK</h3>
    <form id="taskForm">
      <label>SELECT AGENT</label>
      <select name="agent" required>
        ${Object.entries(agents).map(([name, role]) =>
          `<option value="${name}">${name} - ${role}</option>`
        ).join("")}
      </select>
      <label>TASK DESCRIPTION</label>
      <textarea name="description" required
        placeholder="Describe what the agent should prepare..."></textarea>
      <button class="primary" type="submit">CREATE TASK</button>
    </form>
    <p id="taskMessage" aria-live="polite"></p>
  `;
}

async function taskQueue() {
  const tasks = await api("/api/tasks");

  if (!tasks.length) return "<p>No tasks created yet.</p>";

  return tasks.map(task => `
    <article class="agent">
      <h3>#${task.id} · ${escapeHTML(task.agent)}</h3>
      <p>${escapeHTML(task.description)}</p>
      <span>${escapeHTML(task.status).toUpperCase()}</span>
      ${task.status === "pending_approval" ? `
        <button class="primary approveTask"
          data-id="${Number(task.id)}">APPROVE TASK</button>
      ` : ""}
    </article>
  `).join("");
}

async function showPage(page) {
  const content = pages[page] || pages.home;

  navButtons.forEach(button => {
    button.classList.toggle("active", button.dataset.page === page);
  });

  document.querySelector("#pageTitle").textContent = content[0];

  workspace.innerHTML = `
    <p class="nav-title">MONARCH WORKSPACE</p>
    <h2>${content[0]}</h2>
    <p>${content[1]}</p>
    <span class="system-tag">MONARCH CORE • READY</span>
    <div id="pageTools">Loading...</div>
  `;

  const tools = document.querySelector("#pageTools");

  try {
    if (page === "home" || page === "agents" ||
        page === "thumbnail" || page === "video" ||
        page === "publishing") {
      tools.innerHTML = taskForm() +
        "<h3>APPROVAL QUEUE</h3><div id='taskList'>Loading...</div>";

      document.querySelector("#taskList").innerHTML =
        await taskQueue();
    } else if (page === "analytics") {
      tools.innerHTML =
        "<p>Analytics will appear after an official data source is connected.</p>";
    } else {
      tools.innerHTML = "<p>Module setup is in progress.</p>";
    }
  } catch (error) {
    tools.textContent = "Connection error: " + error.message;
  }
}

workspace.addEventListener("submit", async event => {
  if (event.target.id !== "taskForm") return;

  event.preventDefault();

  const form = new FormData(event.target);
  const message = document.querySelector("#taskMessage");

  try {
    const task = await api("/api/tasks", {
      method: "POST",
      body: JSON.stringify({
        agent: form.get("agent"),
        description: form.get("description")
      })
    });

    message.textContent =
      `Task #${task.id} created. Waiting for your approval.`;

    await showPage("home");
  } catch (error) {
    message.textContent = error.message;
  }
});

workspace.addEventListener("click", async event => {
  const button = event.target.closest(".approveTask");
  if (!button) return;

  if (!confirm("Approve this task?")) return;

  button.disabled = true;

  try {
    await api(`/api/tasks/${button.dataset.id}/approve`, {
      method: "POST",
      body: "{}"
    });

    await showPage("home");
  } catch (error) {
    alert(error.message);
    button.disabled = false;
  }
});

navButtons.forEach(button => {
  button.addEventListener("click", () => showPage(button.dataset.page));
});

document.querySelectorAll("[data-go]").forEach(button => {
  button.addEventListener("click", () => showPage(button.dataset.go));
});

showPage("home");

console.log("MONARCH COMMAND INTERFACE READY");
