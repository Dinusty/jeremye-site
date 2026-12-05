// About page: click or tap a timeline role to highlight the skill and tool chips used in it.
// Data comes from the Role Skills Editor artifact (map/main).
(function () {
  var ROLE_SKILLS = {
    "ad": [
      "Art Direction",
      "Environment Art",
      "Team Leadership",
      "Giving Feedback",
      "Communication",
      "Onboarding & Documentation",
      "Snowdrop",
      "Level Art & Layout",
      "Lighting & Mood",
      "Mentoring & Teaching",
      "Cross-Discipline Collaboration",
      "Problem Solving",
      "Production Planning & Pipelines",
      "Feedback Triage & Prioritization",
      "Cross-Team Coordination",
      "Blender",
      "Photoshop",
      "Perforce",
      "Confluence",
      "Jira",
      "Miro",
      "RedPen Feedback",
      "In Engine Examples",
      "Props & Asset Creation"
    ],
    "artist": [
      "Environment Art",
      "Level Art & Layout",
      "Modular Sets & Architecture",
      "Set Dressing & Environmental Storytelling",
      "Lighting & Mood",
      "Narrative Scene Creation",
      "Player Social Hubs",
      "Cross-Discipline Collaboration",
      "Problem Solving",
      "Snowdrop",
      "Photoshop",
      "Perforce",
      "Jira",
      "Confluence",
      "Backlog Estimation & Scoping",
      "Asset Request Management",
      "Risk Mitigation",
      "Feedback Triage & Prioritization",
      "Playtesting & Experience Review",
      "Blender",
      "Modo",
      "Props & Asset Creation"
    ],
    "fls": [
      "Environment Art",
      "Level Art & Layout",
      "Props & Asset Creation",
      "Digital Sculpting",
      "Lighting & Mood",
      "Narrative Scene Creation",
      "Set Dressing & Environmental Storytelling",
      "Modular Sets & Architecture",
      "Communication",
      "Problem Solving",
      "Playtesting & Experience Review",
      "3ds Max",
      "Photoshop",
      "Perforce",
      "ZBrush",
      "Maya"
    ],
    "lead": [
      "Environment Art",
      "Team Leadership",
      "Giving Feedback",
      "Mentoring & Teaching",
      "Cross-Discipline Collaboration",
      "Communication",
      "Problem Solving",
      "Production Planning & Pipelines",
      "Backlog Estimation & Scoping",
      "Asset Request Management",
      "Risk Mitigation",
      "Feedback Triage & Prioritization",
      "Co-Development Management",
      "Onboarding & Documentation",
      "Playtesting & Experience Review",
      "Cross-Team Coordination",
      "Snowdrop",
      "Level Art & Layout",
      "Props & Asset Creation",
      "Blender",
      "ZBrush",
      "Photoshop",
      "Perforce",
      "Substance Painter",
      "Jira",
      "Confluence",
      "Miro",
      "RedPen Feedback",
      "In Engine Examples",
      "Art Direction"
    ],
    "turn10": [
      "3ds Max",
      "Perforce",
      "Photoshop",
      "Props & Asset Creation",
      "Digital Sculpting",
      "Set Dressing & Environmental Storytelling",
      "Modular Sets & Architecture",
      "Level Art & Layout",
      "Environment Art",
      "Fuel Game Engine"
    ],
    "wb": [
      "Environment Art",
      "Lighting & Mood",
      "Props & Asset Creation",
      "Level Art & Layout",
      "Modular Sets & Architecture",
      "Set Dressing & Environmental Storytelling",
      "Narrative Scene Creation",
      "3ds Max",
      "Perforce",
      "Photoshop",
      "Problem Solving",
      "Communication",
      "Playtesting & Experience Review",
      "Snowblind Editor",
      "Digital Sculpting"
    ],
    "zombie": [
      "Environment Art",
      "Props & Asset Creation",
      "Unreal Engine",
      "Photoshop",
      "Perforce",
      "3ds Max",
      "Modular Sets & Architecture",
      "Set Dressing & Environmental Storytelling",
      "Lighting & Mood",
      "Narrative Scene Creation",
      "Level Art & Layout",
      "Communication",
      "Problem Solving",
      "Playtesting & Experience Review"
    ]
  };

  var roles = document.querySelectorAll(".timeline li[data-role]");
  var chips = document.querySelectorAll(".chips li");
  if (!roles.length || !chips.length) return;
  var grid = document.querySelector(".cv-grid");

  // Select a role: its chips turn on; with glow, they flash brighter and settle.
  function select(role, glow) {
    var used = ROLE_SKILLS[role.getAttribute("data-role")] || [];
    grid.classList.add("role-active");
    roles.forEach(function (r) {
      r.classList.toggle("is-active", r === role);
      r.setAttribute("aria-pressed", r === role ? "true" : "false");
    });
    chips.forEach(function (c) {
      var on = used.indexOf(c.textContent.trim()) !== -1;
      c.classList.toggle("is-used", on);
      c.classList.remove("glow");
      if (on && glow) { void c.offsetWidth; c.classList.add("glow"); }
    });
  }

  roles.forEach(function (role) {
    role.setAttribute("role", "button");
    role.addEventListener("click", function () { select(role, true); });
    role.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); select(role, true); }
    });
  });

  // Start with the current (first) role selected, no glow.
  select(roles[0], false);
})();
