import { Hono } from 'hono'

export const app = new Hono()

app.get('/', (c) => c.json({ app: 'tomatv-iim', env: process.env.ENV ?? 'local' }))

app.get('/health', (c) => c.json({ status: 'ok' }))
