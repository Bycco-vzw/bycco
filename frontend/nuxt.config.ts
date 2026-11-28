import vuetify, { transformAssetUrls } from 'vite-plugin-vuetify'

export default defineNuxtConfig({
  app: {
    head: {
      link: [
        {
          rel: 'stylesheet',
          href: '/css/bycco.css',
        },
      ],
    },
  },

  build: {
    transpile: ['vuetify'],
  },

  css: [
    'vuetify/lib/styles/main.sass',
    '@mdi/font/css/materialdesignicons.min.css',
  ],

  devtools: {
    timeline: {
      enabled: true
    }
  },

  experimental: {
    payloadExtraction: false,
  },

  googleSignIn: {
    clientId: '464711449307-7j2oecn3mkfs1eh3o7b5gh8np3ebhrdp.apps.googleusercontent.com'
  },

  modules: [
    '@pinia/nuxt',
    'nuxt-vue3-google-signin',
    async (options, nuxt) => {
      nuxt.hooks.hook('vite:extendConfig',
        config => config.plugins.push(vuetify())
      )
    },
  ],

  nitro: {
    prerender: {
      crawlLinks: true,
      failOnError: false,
    }
  },

  runtimeConfig: {
    public: {
      apiUrl: process.env.API_URL || 'http://localhost:8000/',
      repo_branch: 'master',
    },
  },

  vite: {
    vue: {
      template: {
        transformAssetUrls
      }
    },
    server: {
      fs: {
        strict: false,
        allow: ['/']
      }
    }
  },

  compatibilityDate: '2025-10-04',
})