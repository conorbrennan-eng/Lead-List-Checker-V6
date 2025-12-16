import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'Lead List Checker V6',
  description: 'Analyze and score lead data based on seniority and job functions',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
