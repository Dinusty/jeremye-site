// About page: hover, focus or tap a timeline role to highlight the skill and tool chips used in it.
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
      "ZBrush"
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
      "In Engine Examples"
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
      "Snowblind Editor"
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
  var pinned = null;

  var shown = null;

  function show(role, glow) {
    var used = ROLE_SKILLS[role.getAttribute("data-role")] || [];
    var changed = role !== shown;
    shown = role;
    grid.classList.add("role-active");
    roles.forEach(function (r) { r.classList.toggle("is-active", r === role); });
    chips.forEach(function (c) {
      var on = used.indexOf(c.textContent.trim()) !== -1;
      c.classList.toggle("is-used", on);
      // Replay the glow each time a different role lights this chip up.
      if (changed || glow) {
        c.classList.remove("glow");
        if (on && glow) { void c.offsetWidth; c.classList.add("glow"); }
      }
    });
  }

  function clear() {
    if (pinned) { show(pinned); return; }
    shown = null;
    grid.classList.remove("role-active");
    roles.forEach(function (r) { r.classList.remove("is-active"); });
    chips.forEach(function (c) { c.classList.remove("is-used", "glow"); });
  }

  roles.forEach(function (role) {
    role.addEventListener("mouseenter", function () { show(role); });
    role.addEventListener("mouseleave", clear);
    role.addEventListener("focus", function () { show(role); });
    role.addEventListener("blur", clear);
    // Tap (or click) pins a role so it stays highlighted while scrolling to the chips; tap again to unpin.
    role.addEventListener("click", function () {
      pinned = pinned === role ? null : role;
      if (pinned) show(role, true); else clear();
    });
  });
})();
