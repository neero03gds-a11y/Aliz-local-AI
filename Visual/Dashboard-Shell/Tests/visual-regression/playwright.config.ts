import { defineConfig, devices } from "@playwright/test";

export default defineConfig({
  testDir: ".",
  testMatch: "dashboard.visual.spec.ts",
  fullyParallel: false,
  timeout: 60000,
  retries: 0,
  reporter: [["list"], ["html", { open: "never", outputFolder: "report" }]],
  expect: { timeout: 15000, toHaveScreenshot: { animations: "disabled", caret: "initial", maxDiffPixelRatio: 0.01, scale: "css" } },
  use: { baseURL: "http://localhost:3000", colorScheme: "dark", locale: "hu-HU", reducedMotion: "reduce", trace: "retain-on-failure" },
  webServer: {
    command: "./node_modules/.bin/vinext dev",
    cwd: "../../Prototype",
    url: "http://localhost:3000",
    reuseExistingServer: true,
    timeout: 120000
  },
  projects: [
    { name: "desktop", use: { ...devices["Desktop Chrome"], browserName: "chromium", viewport: { width: 1440, height: 960 } } },
    { name: "tablet", use: { ...devices["iPad (gen 7)"], browserName: "chromium", viewport: { width: 820, height: 1180 } } },
    { name: "mobile", use: { ...devices["iPhone 13"], browserName: "chromium", viewport: { width: 390, height: 844 } } }
  ],
  snapshotPathTemplate: "{testDir}/{testFilePath}-snapshots/{projectName}/{arg}{ext}"
});
