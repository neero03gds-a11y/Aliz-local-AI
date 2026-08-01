export const previewMetrics = [
  { id: "cpu", label: "CPU", value: "28%", progress: 28, detail: "2,4 GHz · 8 mag" },
  { id: "memory", label: "Memória", value: "46%", progress: 46, detail: "7,3 / 16 GB" },
  { id: "storage", label: "Tárhely", value: "62%", progress: 62, detail: "620 GB / 1 TB" },
] as const;

export const navigationKeys = [
  "overview", "conversation", "tasks", "approvals", "system", "knowledge", "providers", "capabilities",
  "integrations", "platform", "monitors", "activity", "owner", "settings",
] as const;
