const env = process.env.NEXT_PUBLIC_ENV
const assets = `https://tomatv-iim-${env}-assets.s3.eu-north-1.amazonaws.com`

export default function Home() {
  return (
    <main style={{ minHeight: '100vh', display: 'grid', placeItems: 'center', textAlign: 'center', padding: 16 }}>
      <div>
        <img src={`${assets}/logo.png`} alt="Logo" width={120} />
        <h1 style={{ fontSize: 24, margin: '24px 0 8px' }}>tomatv-iim</h1>
        <p style={{ margin: 0, color: '#6e6e76' }}>Environnement : {env}</p>
      </div>
    </main>
  )
}
