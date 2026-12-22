const pageContent = {
  home: {
    title: "MONARCH COMMAND CENTER",
    description: "Your AI management system is ready."
  },
  agents: {
    title: "ELITE AI AGENTS",
    description: "AIRA, KAEL, RAVEN and ZYRON. Each agent has a dedicated role."
  },
  chat: {
    title: "MONARCH AI",
    description: "Your master AI brain. Chat integration will be connected later."
  },
  video: {
    title: "VIDEO STUDIO",
    description: "Plan and manage your video production workflow."
  },
  thumbnail: {
    title: "THUMBNAIL STUDIO",
    description: "AIRA will help plan thumbnail concepts and designs."
  },
  publishing: {
    title: "PUBLISHING CENTER",
    description: "Review content before approving any publication."
  },
  analytics: {
    title: "ANALYTICS CENTER",
    description: "Track performance when official platform data is connected."
  },
  reports: {
    title: "WEEKLY REPORTS",
    description: "Review your team's weekly activity and progress."
  },
  settings: {
    title: "SYSTEM SETTINGS",
    description: "Configure your SHADOW MONARCH workspace."
  }
};

const workspace = document.querySelector(".workspace");
const navButtons = document.querySelectorAll(".nav");

function showPage(page) {
  const content = pageContent[page] || pageContent.home;

  navButtons.forEach(button => {
    button.classList.toggle("active", button.dataset.page === page);
  });

  if (workspace) {
    workspace.innerHTML = `
      <div class="workspace-content">
        <p class="nav-title">MONARCH WORKSPACE</p>
        <h2>${content.title}</h2>
        <p>${content.description}</p>
        <span class="system-tag">MONARCH CORE • READY</span>
      </div>
    `;
  }
}

navButtons.forEach(button => {
  button.addEventListener("click", () => {
    showPage(button.dataset.page);
  });
});

showPage("home");

console.log("SHADOW MONARCH AI interface loaded.");
