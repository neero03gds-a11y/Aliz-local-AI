import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "ALL-is-One Dashboard Shell",
  description:
    "Az ALL-is-One lokalizált, akadálymentes alkalmazáshéja és rendszer-irányítópultja.",
  icons: {
    icon: "/all-is-one-icon.png",
    shortcut: "/all-is-one-icon.png",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="hu">
      <body>{children}</body>
    </html>
  );
}
