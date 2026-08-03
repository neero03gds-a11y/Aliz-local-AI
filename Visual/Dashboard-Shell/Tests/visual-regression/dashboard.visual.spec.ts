import { expect, test, type Page } from "@playwright/test";

const personalizationKey = "all-is-one-personalization-v1";
const layoutKey = "all-is-one-shell-layout-v1";

async function cleanVisualState(page: Page) {
  await page.addInitScript(({ personalizationKey, layoutKey }) => {
    localStorage.removeItem(personalizationKey);
    localStorage.removeItem(layoutKey);
  }, { personalizationKey, layoutKey });
  await page.goto("/");
  await page.locator(".dashboard-shell").waitFor();
}

async function switchToEnglish(page: Page) {
  await page.getByRole("button", { name: "文 hu-HU" }).click();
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
    await page.getByRole("button", { name: "G Gábor ⌄" }).click();
    await page.getByRole("menuitem", { name: "◐ Megjelenés és felület Téma, betűméret és Dashboard ›" }).click();
    const settings = page.locator(".surface-settings");
    await expect(settings).toHaveScreenshot("settings-themes-hu.png");
    await settings.getByRole("button", { name: "◇ Akadálymentesség" }).click();
    await expect(settings).toHaveScreenshot("settings-accessibility-hu.png");
  });

  test("high contrast and shortcut hints", async ({ page }) => {
    await page.evaluate(({ personalizationKey }) => {
      localStorage.setItem(personalizationKey, JSON.stringify({ theme: "high-contrast", contrast: "high", strongFocus: true, showShortcutHints: true }));
    }, { personalizationKey });
    await page.reload();
    await page.locator(".approval-action").hover();
    await expect(page.locator(".dashboard-shell")).toHaveScreenshot("high-contrast-shortcut-hint-hu.png");
  });
});
