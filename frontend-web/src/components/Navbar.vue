<template>
  <nav class="navbar">
    <div class="container">
      <div class="navbar-brand">
        <div class="logo">
          <svg width="40" height="40" viewBox="0 0 40 40" fill="none">
            <rect width="40" height="40" rx="8" fill="#0066CC"/>
            <path d="M12 20L18 26L28 14" stroke="white" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
          <span>富尔康</span>
        </div>
      </div>
      <ul class="nav-menu" :class="{ active: menuOpen }">
        <li v-for="item in navItems" :key="item.id">
          <a 
            :href="`#${item.id}`" 
            class="nav-link" 
            :class="{ active: activeSection === item.id }"
            @click.prevent="handleNavClick(item.id)"
          >
            {{ item.label }}
          </a>
        </li>
      </ul>
      <div class="hamburger" :class="{ active: menuOpen }" @click="toggleMenu">
        <span></span>
        <span></span>
        <span></span>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { ref } from 'vue';

const props = defineProps({
  activeSection: {
    type: String,
    default: 'home'
  }
});

const emit = defineEmits(['navigate']);

const menuOpen = ref(false);

const navItems = [
  { id: 'home', label: '首页' },
  { id: 'about', label: '关于我们' },
  { id: 'services', label: '服务范围' },
  { id: 'products', label: '产品中心' },
  { id: 'contact', label: '联系我们' }
];

const toggleMenu = () => {
  menuOpen.value = !menuOpen.value;
};

const handleNavClick = (sectionId) => {
  menuOpen.value = false;
  emit('navigate', sectionId);
};
</script>

<style scoped>
.hamburger.active span:nth-child(1) {
  transform: rotate(45deg) translate(6px, 6px);
}

.hamburger.active span:nth-child(2) {
  opacity: 0;
}

.hamburger.active span:nth-child(3) {
  transform: rotate(-45deg) translate(6px, -6px);
}
</style>
