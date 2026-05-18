<template>
  <footer class="footer">
    <div class="footer-bottom">
      <p>&copy; {{ currentYear }} 四川富尔康电子科技有限公司 版权所有</p>
    </div>
  </footer>
</template>

<script setup>
import { computed } from 'vue';

const currentYear = computed(() => new Date().getFullYear());
</script>
