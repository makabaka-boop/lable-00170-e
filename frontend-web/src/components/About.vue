<template>
  <section id="about" class="about">
    <div class="container">
      <div class="section-header">
        <h2>关于富尔康</h2>
        <p>专业、专注、专心的电子制造服务商</p>
      </div>
      <div class="about-content">
        <div class="about-text">
          <h3>公司简介</h3>
          <p>{{ data.intro || '四川富尔康电子科技有限公司是一家专业从事电子元件贴片加工的高新技术企业。公司拥有先进的SMT生产设备、完善的质量管理体系和经验丰富的技术团队。' }}</p>
          <div class="about-stats">
            <div class="stat">
              <h4>{{ data.experience || '15+' }}</h4>
              <p>年行业经验</p>
            </div>
            <div class="stat">
              <h4>{{ data.clients || '500+' }}</h4>
              <p>合作客户</p>
            </div>
            <div class="stat">
              <h4>{{ data.qualityRate || '99.8%' }}</h4>
              <p>产品合格率</p>
            </div>
            <div class="stat">
              <h4>{{ data.responseTime || '24h' }}</h4>
              <p>快速响应</p>
            </div>
          </div>
        </div>
        <div class="about-image">
          <img 
            v-if="mediaType === 'image'"
            :src="mediaUrl" 
            alt="SMT生产车间" 
            loading="lazy"
            @error="handleImageError"
          />
          <video 
            v-else
            controls 
            preload="metadata"
            :src="mediaUrl"
          >
            您的浏览器不支持视频播放。
          </video>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { computed } from 'vue';

const props = defineProps({
  data: {
    type: Object,
    default: () => ({})
  }
});

const defaultImageUrl = 'https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=800&h=600&fit=crop&auto=format';

const mediaType = computed(() => {
  return props.data.mediaType || 'image';
});

const mediaUrl = computed(() => {
  return props.data.mediaUrl || props.data.imageUrl || defaultImageUrl;
});

const handleImageError = (e) => {
  e.target.src = defaultImageUrl;
};
</script>
