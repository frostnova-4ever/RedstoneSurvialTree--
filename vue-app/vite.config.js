import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// https://vite.dev/config/
export default defineConfig({
    plugins: [vue()],
    server: {
        proxy: {
            '/docs': {
                target: 'http://localhost:5174',
                changeOrigin: true
            }
        }
    }
})