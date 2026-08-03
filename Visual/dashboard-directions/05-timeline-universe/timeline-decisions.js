const branchData = {
  balanced: ["Kiegyensúlyozott bevezetés", "78%", "12 hét", "Alacsony"],
  fast: ["Gyorsított vizuális integráció", "54%", "6 hét", "Magasabb"],
  research: ["Kiterjesztett témakutatás", "66%", "24 hét", "Alacsony"],
};
const branchDataEn = {
  balanced: ["Balanced adoption", "78%", "12 weeks", "Low"],
  fast: ["Accelerated visual integration", "54%", "6 weeks", "Higher"],
  research: ["Extended theme research", "66%", "24 weeks", "Low"]
};
const activeBranchData = new URLSearchParams(window.location.search).get("lang") === "en" ? branchDataEn : branchData;

document.querySelectorAll("[data-branch]").forEach((branch) => branch.addEventListener("click", () => {
  document.querySelectorAll("[data-branch]").forEach((item) => item.classList.remove("recommended"));
  branch.classList.add("recommended");
  const [title, confidence, duration, risk] = activeBranchData[branch.dataset.branch];
  document.querySelector(".comparison-panel h2").textContent = title;
  document.querySelector(".confidence strong").textContent = confidence;
  document.querySelector(".confidence b").style.width = confidence;
  const values = document.querySelectorAll(".comparison-panel dd");
  values[0].textContent = duration;
  values[1].textContent = risk;
}));
