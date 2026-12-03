import { serve } from '@hono/node-server'
import { app } from './app.mjs'

serve({ fetch: app.fetch, port: 3001 }, (info) => {
  console.log(`API sur http://localhost:${info.port}`)
})
