import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import cesium from 'vite-plugin-cesium'

export default defineConfig({
  base: './',          // relative, so that a finished site works at any address, also in a subfolder
  plugins: [
    react(),
    cesium(),
  ],
  preview: {
    allowedHosts: ['all', '.railway.app'],
  },
})
