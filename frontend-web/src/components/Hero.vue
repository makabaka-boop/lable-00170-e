<template>
  <section id="home" class="hero">
    <div class="hero-background-animation">
      <div class="blob blob-1"></div>
      <div class="blob blob-2"></div>
      <div class="blob blob-3"></div>
      <div class="grid-background"></div>
    </div>
    
    <div class="hero-inner">
      <div class="hero-content">
        <div class="hero-badge">
          <span class="badge-icon">⭐</span>
          <span>{{ data.badge || '行业领先的SMT贴片制造商' }}</span>
        </div>
        
        <h1 class="hero-title">
          <span class="title-line">{{ data.title || '精密电子制造' }}</span>
          <span class="title-highlight">品质保证</span>
        </h1>
        
        <p class="hero-subtitle">{{ data.subtitle || '专业的SMT贴片加工服务，为全球客户提供高精度、高效率的电子元件组装解决方案' }}</p>
        
        <div class="hero-stats">
          <div class="stat-item">
            <div class="stat-number">{{ data.stat1Value || '15+' }}</div>
            <div class="stat-label">年行业经验</div>
          </div>
          <div class="stat-item">
            <div class="stat-number">{{ data.stat2Value || '500+' }}</div>
            <div class="stat-label">合作客户</div>
          </div>
          <div class="stat-item">
            <div class="stat-number">{{ data.stat3Value || '99.8%' }}</div>
            <div class="stat-label">产品合格率</div>
          </div>
        </div>
        
        <div class="hero-buttons">
          <button class="btn btn-primary btn-lg" @click="$emit('consult')">
            <span>{{ data.button1Text || '立即咨询' }}</span>
          </button>
          <button class="btn btn-secondary btn-lg" @click="$emit('learn-more')">
            <span>{{ data.button2Text || '了解更多' }}</span>
          </button>
        </div>
      </div>

      <div class="hero-illustration">
        <HeroSvg />
      </div>
    </div>
  </section>
</template>

<script setup>
import HeroSvg from './HeroSvg.vue';

defineProps({
  data: {
    type: Object,
    default: () => ({})
  }
});

defineEmits(['consult', 'learn-more']);
</script>
