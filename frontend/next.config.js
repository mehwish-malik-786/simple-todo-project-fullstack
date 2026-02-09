/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  experimental: {
    serverComponentsExternalPackages: ['@swc/helpers'],
  },
  env: {
    NEXT_PUBLIC_API_URL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'
  },
  // Disable any automatic redirects that might be causing issues
  async redirects() {
    return [
      // Don't redirect the main page to /login automatically
      // Only protect the route at the component level
    ]
  }
}

module.exports = nextConfig