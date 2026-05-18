<template>
  <section id="products" class="products">
    <div class="container">
      <div class="section-header">
        <h2>产品中心</h2>
        <p>涵盖多个行业的电子制造解决方案</p>
      </div>
      <div class="products-grid">
        <div 
          v-for="(product, index) in displayProducts" 
          :key="product.id || index"
          class="product-card"
          :style="{ animationDelay: `${index * 0.1}s` }"
        >
          <div class="product-image">
            <img 
              :src="product.imageUrl || placeholderImage" 
              :alt="product.name"
              loading="lazy"
              @error="handleImageError($event, product)"
            />
          </div>
          <h3>{{ product.name }}</h3>
          <p>{{ product.description }}</p>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { computed } from 'vue';
import placeholderImage from '@/assets/images/placeholder-300x200.svg';

const props = defineProps({
  products: {
    type: Array,
    default: () => []
  }
});

const defaultProducts = [
  { id: 1, name: '消费电子', description: '手机、平板、智能穿戴等消费类电子产品的贴片加工', imageUrl: '' },
  { id: 2, name: '工业控制', description: '工业控制器、PLC、变频器等工业设备的电子组件', imageUrl: '' },
  { id: 3, name: '通信设备', description: '5G基站、路由器、交换机等通信设备的高精度贴片', imageUrl: '' },
  { id: 4, name: '医疗设备', description: '医疗监测设备、诊断仪器等医疗电子产品的组装', imageUrl: '' },
  { id: 5, name: '汽车电子', description: '车载控制系统、传感器等汽车电子产品的精密制造', imageUrl: '' },
  { id: 6, name: '新能源', description: '光伏逆变器、储能系统等新能源设备的电子组件', imageUrl: '' }
];

const displayProducts = computed(() => {
  return props.products.length > 0 ? props.products : defaultProducts;
});

const handleImageError = (e, product) => {
  e.target.src = placeholderImage;
};
</script>

<style scoped>
.product-card {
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
