import path from "node:path";
import { pathToFileURL } from "node:url";

const [dashboardRoot, portText = "3000"] = process.argv.slice(2);
if (!dashboardRoot) {
  console.error("Dashboard root is required.");
  process.exit(2);
}

const port = Number.parseInt(portText, 10);
if (!Number.isInteger(port) || port < 1 || port > 65535) {
  console.error("Dashboard port must be between 1 and 65535.");
  process.exit(2);
}

const serverModule = path.join(
  dashboardRoot,
  "node_modules",
  "vinext",
  "dist",
  "server",
  "prod-server.js",
);
const { startProdServer } = await import(pathToFileURL(serverModule).href);

await startProdServer({
  port,
  host: "127.0.0.1",
  outDir: path.join(dashboardRoot, "dist"),
  purpose: "ALL-is-One Developer Alpha",
});
