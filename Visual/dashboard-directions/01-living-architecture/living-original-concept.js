const spaces = {
  projects: ["PROJECTS", "Közös projekt- és feladattér.", ["Projektek", "Feladatok", "Jóváhagyások"]],
  operations: ["OPERATIONS", "A rendszer működési áttekintése.", ["Áttekintés", "Rendszerkép", "Monitorok", "Aktivitás"]],
  memory: ["MEMORY", "Ellenőrzött memória- és tudástér.", ["Memória", "Tudás", "Képességek"]],
  relationships: ["RELATIONSHIPS", "Kapcsolatok és adatútvonalak.", ["Integrációk", "AI-szolgáltatók", "Kapcsolat"]],
  core: ["CORE", "Védett Core- és Policy-állapot.", ["Core-állapot", "Policy", "Jogosultságok"]],
  garage: ["GARAGE", "Eszközök és távoli platformok technikai tere.", ["Platformok", "Eszközök", "Automatizálás"]],
  machine: ["MACHINE ROOM", "Infrastruktúra és erőforrások gépészeti tere.", ["Infrastruktúra", "Erőforrások", "Szolgáltatások"]],
  basement: ["ARCHIVE", "Mentések és hosszú távú rendszerelőzmények.", ["Mentések", "Verziók", "Naplók", "Karantén"]]
};
const inspector = document.querySelector(".space-inspector");
const scene = document.querySelector(".living-scene");
const cameraReturn = document.querySelector(".camera-return");
let activeSpace;
document.querySelectorAll("[data-space]").forEach((button) => button.addEventListener("click", () => {
  activeSpace = button; const [title, description, functions] = spaces[button.dataset.space];
  inspector.querySelector("[data-title]").textContent = title;
  inspector.querySelector("[data-description]").textContent = description;
  inspector.querySelector("[data-functions]").innerHTML = functions.map((item) => `<button type="button">${item}<i>›</i></button>`).join("");
  scene.dataset.cameraTarget = button.dataset.space;
  scene.classList.add("camera-transition");
  const delay = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 520;
  window.setTimeout(() => { inspector.hidden = false; cameraReturn.hidden = false; inspector.querySelector("[data-close]").focus(); }, delay);
}));
function returnToAtrium(){ inspector.hidden = true; cameraReturn.hidden = true; scene.classList.remove("camera-transition"); delete scene.dataset.cameraTarget; activeSpace?.focus(); }
inspector.querySelector("[data-close]").addEventListener("click", returnToAtrium);
cameraReturn.addEventListener("click", returnToAtrium);
document.addEventListener("keydown", (event) => { if(event.key === "Escape" && !inspector.hidden) returnToAtrium(); });
