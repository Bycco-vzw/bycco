<script setup>
useHead({
  script: [{ src: "/js/redirect.js" }],
})
</script>

<template>
  <v-app>
    <v-main>
      <slot />
    </v-main>
  </v-app>
</template>

<style scoped>
a {
  text-decoration: none;
  color: black;
}

a.copyright {
  color: white;
}

a:link,
a:hover {
  text-decoration: none;
}

a:hover {
  font-weight: 700;
}

footer div {
  margin: auto;
}

.footer2 {
  margin-bottom: 50px;
}
</style>
