"use client";

export const remoteConsentSessionEvent = "all-is-one-remote-consent-session-changed";
const storageKey = "all-is-one-remote-consent-session-v1";

export function readRemoteConsentSession(): boolean {
  if (typeof window === "undefined") return false;
  return window.sessionStorage.getItem(storageKey) === "granted";
}

export function writeRemoteConsentSession(granted: boolean): void {
  if (typeof window === "undefined") return;
  if (granted) window.sessionStorage.setItem(storageKey, "granted");
  else window.sessionStorage.removeItem(storageKey);
  window.dispatchEvent(new CustomEvent(remoteConsentSessionEvent, { detail: granted }));
}
