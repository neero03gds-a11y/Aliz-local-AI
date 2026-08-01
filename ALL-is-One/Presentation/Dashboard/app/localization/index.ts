import { huHU } from "./hu-HU";
import { enUS } from "./en-US";

export type Locale = "hu-HU" | "en-US";
export const catalogs = { "hu-HU": huHU, "en-US": enUS } as const;
export type MessageKey = keyof typeof huHU;
export function messages(locale: Locale): Record<MessageKey, string> {
  return catalogs[locale] as Record<MessageKey, string>;
}
