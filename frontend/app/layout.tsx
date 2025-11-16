import "../styles/globals.css";
import React from "react";

export const metadata = {
  title: "Asana Clone",
  description: "Home, Projects, and Tasks UI clone",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="bg-gray-50 text-gray-900">{children}</body>
    </html>
  );
}

