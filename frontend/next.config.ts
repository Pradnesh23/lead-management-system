import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  /* config options here */
  reactCompiler: true,
  // Enable standalone output for Docker
  output: 'standalone',
  // Only add CSP headers in production
  headers: async () => {
    if (process.env.NODE_ENV === 'production') {
      return [
        {
          source: "/:path*",
          headers: [
            {
              key: "Content-Security-Policy",
              value: "script-src 'self' 'unsafe-eval' 'unsafe-inline'; object-src 'none';"
            }
          ]
        }
      ];
    }
    // No CSP headers in development to avoid eval issues
    return [];
  }
};

export default nextConfig;