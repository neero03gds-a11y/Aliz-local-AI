import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "ALL-is-One Dashboard Preview",
  description:
    "Az ALL-is-One platformfüggetlen, helyi vizuális Dashboard prototípusa.",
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
