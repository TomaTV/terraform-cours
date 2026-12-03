export const metadata = {
  title: 'tomatv-iim',
}

export default function RootLayout({ children }) {
  return (
    <html lang="fr">
      <body style={{ margin: 0, fontFamily: 'system-ui, sans-serif', background: '#fafafa', color: '#1e1e22' }}>
        {children}
      </body>
    </html>
  )
}
