<template>
  <div class="shell">
    <aside class="sidebar">
      <h1>IDX Dashboard</h1>
      <p>Laravel API + Vue Charts</p>

      <nav>
        <RouterLink to="/">Overview</RouterLink>
        <RouterLink to="/fundamental">Fundamental</RouterLink>
        <RouterLink to="/portfolio">Portofolio</RouterLink>
      </nav>
    </aside>

    <main class="content">
      <RouterView />
    </main>
  </div>
</template>

<script setup>
import { RouterLink, RouterView } from 'vue-router'
</script>
