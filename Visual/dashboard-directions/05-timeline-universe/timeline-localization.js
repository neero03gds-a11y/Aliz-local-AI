const timelineEnglish = new Map(Object.entries({
  "Gábor": "Gábor",
  "Idővonal": "Timeline",
  "Áttekintés": "Overview",
  "A központi mag készen áll": "The core is ready",
  "Helyi munkamenet · most": "Local session · now",
  "Keresés vagy parancs": "Search or command",
  "Augusztus 3.": "August 3",
  "Hétfő · 3 esemény": "Monday · 3 events",
  "Napos · PREVIEW": "Sunny · PREVIEW",
  "Helyi profil": "Local profile",
  "Helyi kapcsolat": "Local connection",
  "FŐ FUNKCIÓK": "MAIN FUNCTIONS",
  "Beszélgetés": "Conversation",
  "Feladatok": "Tasks",
  "Jóváhagyások": "Approvals",
  "Rendszerkép": "System view",
  "TUDÁS ÉS KÉPESSÉG": "KNOWLEDGE AND CAPABILITY",
  "Memória és tudás": "Memory and knowledge",
  "AI-szolgáltatók": "AI providers",
  "Képességek": "Capabilities",
  "RENDSZER ÉS PLATFORM": "SYSTEM AND PLATFORM",
  "Integrációk": "Integrations",
  "Platform és eszközök": "Platform and devices",
  "Monitorok": "Monitors",
  "Aktivitás": "Activity",
  "Beállítások": "Settings",
  "IDŐALAPÚ RENDSZERKÉP": "TIME-BASED SYSTEM VIEW",
  "Múlt, jelen és lehetséges jövő": "Past, present and possible futures",
  "A döntések következményei és függőségei egy közös időtérben.": "Consequences and dependencies share one temporal space.",
  "Nap": "Day", "Hónap": "Month", "Év": "Year", "◎ MOST": "◎ NOW",
  "← MÚLT": "← PAST", "MEMÓRIA": "MEMORY", "MOST": "NOW", "JÖVŐ": "FUTURE", "ELŐREJELZÉS": "FORECAST",
  "Dashboard témarendszer": "Dashboard theme system", "Vizuális fejlesztés": "Visual development",
  "Képesség- és tudásháló": "Capability and knowledge graph", "Felületi PREVIEW": "Interface PREVIEW",
  "Developer Alpha": "Developer Alpha", "Mac-Codi munkafolyamat": "Mac-Codi workflow",
  "Kutatás": "Research", "Irányok": "Directions", "Témaválasztás": "Theme selection", "Integráció": "Integration",
  "Specifikáció": "Specification", "PREVIEW UI": "PREVIEW UI", "Átvétel": "Handoff", "Élő snapshot": "Live snapshot",
  "Alap": "Foundation", "Teszt": "Test", "Személyes alpha": "Personal alpha", "Következő kiadás": "Next release",
  "−12 hó": "−12 mo", "−6 hó": "−6 mo", "MA": "TODAY", "+6 hó": "+6 mo", "+12 hó": "+12 mo",
  "Ellenőrzött": "Verified", "Esemény": "Event", "Döntés": "Decision", "Függőség": "Dependency", "Előrejelzés": "Forecast",
  "KIVÁLASZTOTT DÖNTÉS · PREVIEW": "SELECTED DECISION · PREVIEW",
  "Timeline Universe jóváhagyása": "Approve Timeline Universe",
  "TERVEZETT IDŐPONT": "PLANNED TIME", "+3 hónap": "+3 months",
  "A jóváhagyás után kezdődhet a kanonikus témaimplementáció.": "Canonical theme implementation may begin after approval.",
  "Állapot": "State", "Vizuális ellenőrzés": "Visual review", "Eredet": "Origin", "Jogosultság": "Permission", "Tulajdonosi döntés": "Owner decision", "Bizalom": "Confidence",
  "Lehetséges következmények": "Possible consequences", "Egységes időalapú projektkép": "Unified time-based project view", "Látható döntési függőségek": "Visible decision dependencies", "Nagy adatsűrűség desktopon": "High information density on desktop",
  "● Egységes időalapú projektkép": "● Unified time-based project view", "● Látható döntési függőségek": "● Visible decision dependencies", "● Nagy adatsűrűség desktopon": "● High information density on desktop",
  "Hiányzó kapuk": "Missing gates", "Felhasználói vizuális jóváhagyás": "User visual approval", "Akadálymentességi próba": "Accessibility review", "Következmények áttekintése": "Review consequences",
  "◇ Felhasználói vizuális jóváhagyás": "◇ User visual approval", "◇ Akadálymentességi próba": "◇ Accessibility review",
  "HELYI · PREVIEW": "LOCAL · PREVIEW",
  "Segíthetek összehasonlítani a döntési útvonalakat.": "I can compare the decision paths.", "Írj az ALL-is-One-nak…": "Message ALL-is-One…"
}));

if (new URLSearchParams(window.location.search).get("lang") === "en") {
  document.documentElement.lang = "en";
  document.title = "Timeline Universe — ALL-is-One PREVIEW";
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const nodes = []; while (walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach((node) => { const value = node.nodeValue.trim(); if (timelineEnglish.has(value)) node.nodeValue = node.nodeValue.replace(value, timelineEnglish.get(value)); });
  document.querySelectorAll("input").forEach((input) => { if (timelineEnglish.has(input.placeholder)) input.placeholder = timelineEnglish.get(input.placeholder); });
}
