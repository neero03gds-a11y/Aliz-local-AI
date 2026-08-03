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
