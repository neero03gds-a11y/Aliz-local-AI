/** Cloudflare Worker entry point for the vinext-starter template. */
import { handleImageOptimization, DEFAULT_DEVICE_SIZES, DEFAULT_IMAGE_SIZES } from "vinext/server/image-optimization";
import handler from "vinext/server/app-router-entry";

interface Env {
  ASSETS: Fetcher;
  DB: D1Database;
  IMAGES: {
    input(stream: ReadableStream): {
      transform(options: Record<string, unknown>): {
        output(options: { format: string; quality: number }): Promise<{ response(): Response }>;
      };
    };
  };
  ALL_IS_ONE_CORE_API_BASE?: string;
  ALL_IS_ONE_CORE_TOKEN?: string;
}

interface ExecutionContext {
  waitUntil(promise: Promise<unknown>): void;
  passThroughOnException(): void;
}

function runtimeSetting(env: Env | undefined, key: "ALL_IS_ONE_CORE_API_BASE" | "ALL_IS_ONE_CORE_TOKEN"): string | undefined {
  const binding = env?.[key];
  if (binding) return binding;
  if (typeof process !== "undefined") return process.env[key];
  return undefined;
}

// Image security config. SVG sources with .svg extension auto-skip the
// optimization endpoint on the client side (served directly, no proxy).
// To route SVGs through the optimizer (with security headers), set
// dangerouslyAllowSVG: true in next.config.js and uncomment below:
// const imageConfig: ImageConfig = { dangerouslyAllowSVG: true };

const worker = {
  async fetch(request: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    const url = new URL(request.url);

    if (url.pathname === "/api/core/api/dashboard/intent") {
      const coreBase = runtimeSetting(env, "ALL_IS_ONE_CORE_API_BASE");
      const token = runtimeSetting(env, "ALL_IS_ONE_CORE_TOKEN");
      if (!coreBase || !token) {
        return Response.json(
          { status: "failed", reason: "Dashboard Alpha Core transport is not configured." },
          { status: 503 },
        );
      }
      const coreUrl = new URL(coreBase);
      if (coreUrl.protocol !== "http:" || !["127.0.0.1", "localhost"].includes(coreUrl.hostname)) {
        return Response.json(
          { status: "failed", reason: "Dashboard Alpha Core transport must use loopback." },
          { status: 503 },
        );
      }
      coreUrl.pathname = "/api/dashboard/intent";
      coreUrl.search = "";
      const headers = new Headers();
      headers.set("Content-Type", "application/json");
      headers.set("X-ALL-is-One-Dashboard-Token", token);
      const coreResponse = await fetch(coreUrl, {
        method: "POST",
        headers,
        body: await request.text(),
      });
      return new Response(coreResponse.body, {
        status: coreResponse.status,
        headers: {
          "Content-Type": "application/json; charset=utf-8",
          "Cache-Control": "no-store",
        },
      });
    }

    if (url.pathname === "/api/core/api/dashboard/providers") {
      const coreBase = runtimeSetting(env, "ALL_IS_ONE_CORE_API_BASE");
      const token = runtimeSetting(env, "ALL_IS_ONE_CORE_TOKEN");
      if (!coreBase || !token) {
        return Response.json(
          { status: "failed", reason: "Dashboard Alpha Core transport is not configured." },
          { status: 503 },
        );
      }
      const coreUrl = new URL(coreBase);
      if (coreUrl.protocol !== "http:" || !["127.0.0.1", "localhost"].includes(coreUrl.hostname)) {
        return Response.json(
          { status: "failed", reason: "Dashboard Alpha Core transport must use loopback." },
          { status: 503 },
        );
      }
      coreUrl.pathname = "/api/dashboard/providers";
      coreUrl.search = "";
      const coreResponse = await fetch(coreUrl, {
        method: "GET",
        headers: { "X-ALL-is-One-Dashboard-Token": token },
      });
      return new Response(coreResponse.body, {
        status: coreResponse.status,
        headers: {
          "Content-Type": "application/json; charset=utf-8",
          "Cache-Control": "no-store",
        },
      });
    }

    if (url.pathname === "/api/core/api/dashboard/snapshot") {
      const coreBase = runtimeSetting(env, "ALL_IS_ONE_CORE_API_BASE");
      const token = runtimeSetting(env, "ALL_IS_ONE_CORE_TOKEN");
      if (!coreBase || !token) {
        return Response.json({ status: "failed", reason: "Dashboard Alpha Core transport is not configured." }, { status: 503 });
      }
      const coreUrl = new URL(coreBase);
      if (coreUrl.protocol !== "http:" || !["127.0.0.1", "localhost"].includes(coreUrl.hostname)) {
        return Response.json({ status: "failed", reason: "Dashboard Alpha Core transport must use loopback." }, { status: 503 });
      }
      coreUrl.pathname = "/api/dashboard/snapshot";
      coreUrl.search = "";
      const coreResponse = await fetch(coreUrl, {
        method: "GET",
        headers: { "X-ALL-is-One-Dashboard-Token": token },
      });
      return new Response(coreResponse.body, {
        status: coreResponse.status,
        headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
      });
    }

    if (["/api/core/api/dashboard/session/restrict", "/api/core/api/dashboard/session/resume"].includes(url.pathname)) {
      const coreBase = runtimeSetting(env, "ALL_IS_ONE_CORE_API_BASE");
      const token = runtimeSetting(env, "ALL_IS_ONE_CORE_TOKEN");
      if (!coreBase || !token) return Response.json({ status: "failed", reason: "Dashboard Alpha Core transport is not configured." }, { status: 503 });
      const coreUrl = new URL(coreBase);
      if (coreUrl.protocol !== "http:" || !["127.0.0.1", "localhost"].includes(coreUrl.hostname)) return Response.json({ status: "failed", reason: "Dashboard Alpha Core transport must use loopback." }, { status: 503 });
      coreUrl.pathname = url.pathname.replace("/api/core", "");
      coreUrl.search = "";
      const coreResponse = await fetch(coreUrl, { method: "POST", headers: { "X-ALL-is-One-Dashboard-Token": token } });
      return new Response(coreResponse.body, { status: coreResponse.status, headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" } });
    }

    const dashboardGatewayRoutes: Record<string, { method: "GET" | "POST"; corePath: string }> = {
      "/api/core/api/dashboard/capability-graph": { method: "GET", corePath: "/api/dashboard/capability-graph" },
      "/api/core/api/dashboard/capability-readiness": { method: "GET", corePath: "/api/dashboard/capability-readiness" },
      "/api/core/api/dashboard/actions/macos": { method: "GET", corePath: "/api/dashboard/actions/macos" },
      "/api/core/api/dashboard/actions/macos/propose": { method: "POST", corePath: "/api/dashboard/actions/macos/propose" },
      "/api/core/api/dashboard/actions/macos/approve": { method: "POST", corePath: "/api/dashboard/actions/macos/approve" },
      "/api/core/api/dashboard/dictation": { method: "GET", corePath: "/api/dashboard/dictation" },
      "/api/core/api/dashboard/dictation/propose": { method: "POST", corePath: "/api/dashboard/dictation/propose" },
      "/api/core/api/dashboard/dictation/approve": { method: "POST", corePath: "/api/dashboard/dictation/approve" },
      "/api/core/api/dashboard/voice-session": { method: "GET", corePath: "/api/dashboard/voice-session" },
      "/api/core/api/dashboard/voice-session/prepare": { method: "POST", corePath: "/api/dashboard/voice-session/prepare" },
      "/api/core/api/dashboard/voice-session/transition": { method: "POST", corePath: "/api/dashboard/voice-session/transition" },
      "/api/core/api/dashboard/voice-session/segments/drain": { method: "POST", corePath: "/api/dashboard/voice-session/segments/drain" },
      "/api/core/api/dashboard/speech": { method: "GET", corePath: "/api/dashboard/speech" },
      "/api/core/api/dashboard/speech/readback": { method: "POST", corePath: "/api/dashboard/speech/readback" },
      "/api/core/api/dashboard/speech/readback/stop": { method: "POST", corePath: "/api/dashboard/speech/readback/stop" },
      "/api/core/api/dashboard/tasks": { method: "GET", corePath: "/api/dashboard/tasks" },
      "/api/core/api/dashboard/tasks/create": { method: "POST", corePath: "/api/dashboard/tasks/create" },
      "/api/core/api/dashboard/tasks/transition": { method: "POST", corePath: "/api/dashboard/tasks/transition" },
    };
    const dashboardRoute = dashboardGatewayRoutes[url.pathname];
    if (dashboardRoute) {
      const coreBase = runtimeSetting(env, "ALL_IS_ONE_CORE_API_BASE");
      const token = runtimeSetting(env, "ALL_IS_ONE_CORE_TOKEN");
      if (!coreBase || !token) return Response.json({ status: "failed", reason: "Dashboard Alpha Core transport is not configured." }, { status: 503 });
      const coreUrl = new URL(coreBase);
      if (coreUrl.protocol !== "http:" || !["127.0.0.1", "localhost"].includes(coreUrl.hostname)) return Response.json({ status: "failed", reason: "Dashboard Alpha Core transport must use loopback." }, { status: 503 });
      coreUrl.pathname = dashboardRoute.corePath;
      coreUrl.search = "";
      const headers = new Headers({ "X-ALL-is-One-Dashboard-Token": token });
      if (dashboardRoute.method === "POST") headers.set("Content-Type", "application/json");
      const coreResponse = await fetch(coreUrl, {
        method: dashboardRoute.method,
        headers,
        body: dashboardRoute.method === "POST" ? await request.text() : undefined,
      });
      return new Response(coreResponse.body, { status: coreResponse.status, headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" } });
    }

    if (url.pathname === "/api/core/api/dashboard/runtime/shutdown") {
      const coreBase = runtimeSetting(env, "ALL_IS_ONE_CORE_API_BASE");
      const token = runtimeSetting(env, "ALL_IS_ONE_CORE_TOKEN");
      if (!coreBase || !token) {
        return Response.json({ status: "failed", reason: "Dashboard Alpha Core transport is not configured." }, { status: 503 });
      }
      const coreUrl = new URL(coreBase);
      if (coreUrl.protocol !== "http:" || !["127.0.0.1", "localhost"].includes(coreUrl.hostname)) {
        return Response.json({ status: "failed", reason: "Dashboard Alpha Core transport must use loopback." }, { status: 503 });
      }
      coreUrl.pathname = "/api/dashboard/runtime/shutdown";
      coreUrl.search = "";
      const coreResponse = await fetch(coreUrl, {
        method: "POST",
        headers: { "X-ALL-is-One-Dashboard-Token": token },
      });
      return new Response(coreResponse.body, {
        status: coreResponse.status,
        headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
      });
    }

    if (url.pathname === "/_vinext/image") {
      const allowedWidths = [...DEFAULT_DEVICE_SIZES, ...DEFAULT_IMAGE_SIZES];
      return handleImageOptimization(request, {
        fetchAsset: (path) => env.ASSETS.fetch(new Request(new URL(path, request.url))),
        transformImage: async (body, { width, format, quality }) => {
          const result = await env.IMAGES.input(body).transform(width > 0 ? { width } : {}).output({ format, quality });
          return result.response();
        },
      }, allowedWidths);
    }

    return handler.fetch(request, env, ctx);
  },
};

export default worker;
