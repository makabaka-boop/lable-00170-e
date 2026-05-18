<template>
  <section id="services" class="services">
    <div class="container">
      <div class="section-header">
        <h2>核心服务</h2>
        <p>全方位的电子制造解决方案</p>
      </div>
      <div class="services-grid">
        <div 
          v-for="(service, index) in displayServices" 
          :key="service.id || index"
          class="service-card"
          :style="{ animationDelay: `${index * 0.1}s` }"
        >
          <h3>{{ service.title }}</h3>
          <p>{{ service.description }}</p>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { computed } from 'vue';

const props = defineProps({
  services: {
    type: Array,
    default: () => []
  }
});

const defaultServices = [
  { id: 1, title: 'SMT贴片加工', description: '采用国际先进的贴片设备，精度达到±0.1mm，支持0201-BGA等多种元器件贴装' },
  { id: 2, title: '质量检测', description: '配备AOI自动光学检测、X-ray检测等先进设备，确保产品质量100%可控' },
  { id: 3, title: 'PCB组装', description: '提供从设计、打样、小批量到大批量生产的全套PCB组装服务' },
  { id: 4, title: '快速交付', description: '完善的生产计划管理，支持加急订单，最快24小时交付样品' },
  { id: 5, title: '技术支持', description: '专业的技术团队提供全程技术支持，解决生产中的各类问题' },
  { id: 6, title: '数据管理', description: '完整的生产数据追溯系统，支持ISO9001、IPC等国际标准认证' }
];

const displayServices = computed(() => {
  return props.services.length > 0 ? props.services : defaultServices;
});
</script>

<style scoped>
.service-card {
  opacity: 0;
  animation: fadeInUp 0.6s ease-out forwards;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
