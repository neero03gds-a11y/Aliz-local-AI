import type { DashboardProviderOption } from "./dashboard-contract";

export type ProviderPreference = { provider_id: string; model: string };

const preferenceKey = "all-is-one-provider-preference-v1";
export const providerPreferenceEvent = "all-is-one:provider-preference";

export function availableProviders(options: DashboardProviderOption[]): DashboardProviderOption[] {
  return options.filter((option) => option.status === "available" && option.models.length > 0);
}

export function resolveProviderPreference(options: DashboardProviderOption[]): ProviderPreference | null {
  const available = availableProviders(options);
  if (!available.length) return null;
  let saved: ProviderPreference | null = null;
  try {
    saved = JSON.parse(window.localStorage.getItem(preferenceKey) || "null") as ProviderPreference | null;
  } catch {
    window.localStorage.removeItem(preferenceKey);
  }
  const provider = available.find((option) => option.provider_id === saved?.provider_id) || available[0];
  const model = provider.models.includes(saved?.model || "") ? saved!.model : provider.models[0];
  return { provider_id: provider.provider_id, model };
}

export function saveProviderPreference(preference: ProviderPreference): void {
  window.localStorage.setItem(preferenceKey, JSON.stringify(preference));
  window.dispatchEvent(new CustomEvent(providerPreferenceEvent, { detail: preference }));
}

export function providerRoute(
  options: DashboardProviderOption[],
  providerId: string,
): DashboardProviderOption["data_route"] {
  return options.find((option) => option.provider_id === providerId)?.data_route || "unknown";
}
