import { expect, test, type Page } from "@playwright/test";

const personalizationKey = "all-is-one-personalization-v1";
const layoutKey = "all-is-one-shell-layout-v1";

async function cleanVisualState(page: Page) {
  await page.addInitScript(({ personalizationKey, layoutKey }) => {
    if (sessionStorage.getItem("all-is-one-visual-cleaned") === "true") return;
    localStorage.removeItem(personalizationKey);
    localStorage.removeItem(layoutKey);
    sessionStorage.setItem("all-is-one-visual-cleaned", "true");
  }, { personalizationKey, layoutKey });
  await page.goto("/");
  const shell = page.locator(".dashboard-shell");
  await shell.waitFor();
  await page.waitForTimeout(500);
  if ((page.viewportSize()?.width ?? 1440) <= 860) await expect(shell).toHaveClass(/sidebar-compact/);
}

async function switchToEnglish(page: Page) {
  if ((page.viewportSize()?.width ?? 1440) <= 860) {
    await page.locator(".sidebar-toggle").click();
    await expect(page.locator(".dashboard-shell")).toHaveClass(/sidebar-open/);
  }
  await page.locator('.sidebar-footer button[title="Nyelv"]').evaluate((element) => (element as HTMLButtonElement).click());
  if ((page.viewportSize()?.width ?? 1440) <= 860) {
    await page.locator(".sidebar-toggle").click();
    await expect(page.locator(".dashboard-shell")).toHaveClass(/sidebar-compact/);
  }
}

async function waitForResponsiveShell(page: Page) {
  const shell = page.locator(".dashboard-shell");
  await shell.waitFor();
  await page.waitForTimeout(500);
  if ((page.viewportSize()?.width ?? 1440) <= 860) await expect(shell).toHaveClass(/sidebar-compact/);
  return shell;
}

test.describe("Dashboard Shell visual contract", () => {
  test.beforeEach(async ({ page }) => cleanVisualState(page));

  test("static shell · HU", async ({ page }) => {
    await expect(page.locator(".dashboard-shell")).toHaveScreenshot("static-shell-hu.png");
  });

  test("static shell · EN", async ({ page }) => {
    await switchToEnglish(page);
    await expect(page.locator(".dashboard-shell")).toHaveScreenshot("static-shell-en.png");
  });

  test("personalization and accessibility", async ({ page }) => {
    await page.evaluate(({ layoutKey }) => {
      localStorage.setItem(layoutKey, JSON.stringify([{ id: "settings", title: "Beállítások", x: 58, y: 46, width: 820, height: 680, minimized: false, maximized: false, dock: "none", z: 11 }]));
    }, { layoutKey });
    await page.reload();
    await waitForResponsiveShell(page);
    const settings = page.locator(".surface-settings");
    await page.waitForTimeout(500);
    await expect(settings).toHaveScreenshot("settings-themes-hu.png");
    await settings.getByRole("button", { name: "◇ Akadálymentesség" }).click();
    await page.waitForTimeout(500);
    await expect(settings).toHaveScreenshot("settings-accessibility-hu.png");
    await settings.getByRole("button", { name: "◉ Hang és beszéd" }).click();
    await page.waitForTimeout(500);
    await expect(settings).toHaveScreenshot("settings-voice-hu.png");
    await settings.getByLabel("Magyar válaszhang").selectOption("Tünde (Premium)");
    await expect(settings.getByLabel("Magyar válaszhang")).toHaveValue("Tünde (Premium)");
    await page.waitForTimeout(100);
    expect(await page.evaluate(({ personalizationKey }) => JSON.parse(localStorage.getItem(personalizationKey) || "{}").voiceHungarian, { personalizationKey })).toBe("Tünde (Premium)");
  });

  test("collapsed chat can be reopened", async ({ page }) => {
    const shell = page.locator(".dashboard-shell");
    await page.getByRole("button", { name: "Kommunikációs sáv összecsukása" }).click();
    const reopen = page.getByRole("button", { name: "Kommunikációs sáv kinyitása" });
    await expect(reopen).toBeVisible();
    await expect(shell).toHaveScreenshot("chat-collapsed-hu.png");
    await reopen.click();
    await expect(page.locator(".communication-dock")).toBeVisible();
  });

  test("minimized window appears on the Window Shelf", async ({ page }) => {
    await page.evaluate(({ layoutKey }) => {
      localStorage.setItem(layoutKey, JSON.stringify([{ id: "tasks", title: "Feladatok", x: 58, y: 46, width: 620, height: 430, minimized: true, maximized: false, dock: "none", z: 11 }]));
    }, { layoutKey });
    await page.reload();
    const shell = await waitForResponsiveShell(page);
    await expect(page.locator(".window-shelf")).toBeVisible();
    await expect(shell).toHaveScreenshot("window-shelf-hu.png");
  });

  test("docked and mobile full-window layouts", async ({ page }) => {
    const viewport = page.viewportSize() ?? { width: 1440, height: 960 };
    const mobile = viewport.width <= 600;
    const layerWidth = viewport.width > 860 ? viewport.width - 246 : viewport.width;
    const layerHeight = viewport.height - (viewport.width <= 860 ? 58 : 64);
    const makeWindow = (dock: "none" | "left" | "right") => ({ id: "tasks", title: "Feladatok", x: dock === "right" ? layerWidth / 2 + 4 : 8, y: 8, width: dock === "none" ? 620 : layerWidth / 2 - 12, height: dock === "none" ? 430 : layerHeight - 16, minimized: false, maximized: false, dock, z: 11 });
    await page.evaluate(({ layoutKey, item }) => localStorage.setItem(layoutKey, JSON.stringify([item])), { layoutKey, item: makeWindow(mobile ? "none" : "left") });
    await page.reload();
    await waitForResponsiveShell(page);
    let tasksWindow = page.locator(".surface-tasks");
    await expect(tasksWindow).toBeVisible();
    if (mobile) {
      await expect(page).toHaveScreenshot("window-mobile-full-hu.png");
      return;
    }
    await expect(tasksWindow).toHaveClass(/dock-left/);
    await expect(page).toHaveScreenshot("window-docked-left-hu.png");
    await page.evaluate(({ layoutKey, item }) => localStorage.setItem(layoutKey, JSON.stringify([item])), { layoutKey, item: makeWindow("right") });
    await page.reload();
    await waitForResponsiveShell(page);
    tasksWindow = page.locator(".surface-tasks");
    await expect(tasksWindow).toHaveClass(/dock-right/);
    await expect(page).toHaveScreenshot("window-docked-right-hu.png");
  });

  test("Window Shelf restores and docks a window", async ({ page }, testInfo) => {
    test.skip(testInfo.project.name !== "desktop", "Az ablakműveleti menü interakciós szerződése desktopon fut.");
    await page.evaluate(({ layoutKey }) => localStorage.setItem(layoutKey, JSON.stringify([{ id: "tasks", title: "Feladatok", x: 58, y: 46, width: 620, height: 430, minimized: true, maximized: false, dock: "none", z: 11 }])), { layoutKey });
    await page.reload();
    await waitForResponsiveShell(page);
    await page.locator(".shelf-menu-toggle").evaluate((element) => (element as HTMLButtonElement).click());
    await page.getByRole("menuitem", { name: "Dokkolás balra" }).evaluate((element) => (element as HTMLButtonElement).click());
    const tasksWindow = page.locator(".surface-tasks");
    await expect(tasksWindow).toHaveClass(/dock-left/);
    await tasksWindow.getByRole("button", { name: "Dokkolás feloldása" }).click();
    await expect(tasksWindow).toHaveClass(/dock-none/);
  });

  test("capability graph PREVIEW and accessible node navigation", async ({ page }) => {
    await page.evaluate(({ layoutKey }) => localStorage.setItem(layoutKey, JSON.stringify([{ id: "knowledge", title: "Memória, tudás és tárhely", x: 28, y: 24, width: 940, height: 760, minimized: false, maximized: false, dock: "none", z: 14 }])), { layoutKey });
    await page.reload();
    await waitForResponsiveShell(page);
    const graphWindow = page.locator(".surface-knowledge");
    const nodeSelector = (page.viewportSize()?.width ?? 1440) <= 600 ? ".pw-graph-mobile-list>button" : ".pw-graph-node";
    const nodes = graphWindow.locator(nodeSelector);
    await expect(graphWindow.getByText("PREVIEW — nem élő rendszeradat")).toBeVisible();
    await expect(nodes.filter({ hasText: "Kereskedés" })).toBeVisible();
    await expect(nodes.filter({ hasText: "Elfogadási bizonyíték" })).toBeVisible();
    await expect(page).toHaveScreenshot("capability-graph-hu.png");
    await nodes.first().focus();
    await page.keyboard.press("Tab");
    await expect(nodes.nth(1)).toBeFocused();
    await graphWindow.getByRole("button", { name: "Tudás", exact: true }).click();
    await expect(graphWindow.getByRole("heading", { name: "Rendszerarchitektúra", exact: true })).toBeVisible();
    await graphWindow.getByRole("button", { name: "Memória", exact: true }).click();
    await expect(graphWindow.getByRole("heading", { name: "Felületi preferenciák", exact: true })).toBeVisible();
    await switchToEnglish(page);
    await expect(graphWindow.getByText("PREVIEW — not live system data")).toBeVisible();
  });

  test("high contrast and shortcut hints", async ({ page }, testInfo) => {
    test.skip(testInfo.project.name !== "desktop", "A rámutatásos billentyűsúgó desktop pointer-állapot.");
    await page.evaluate(({ personalizationKey }) => {
      localStorage.setItem(personalizationKey, JSON.stringify({ theme: "high-contrast", contrast: "high", strongFocus: true, showShortcutHints: true }));
    }, { personalizationKey });
    await page.reload();
    await page.locator(".approval-action").hover();
    await expect(page.locator(".dashboard-shell")).toHaveScreenshot("high-contrast-shortcut-hint-hu.png");
  });
});
