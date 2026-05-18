<template>
  <div id="app-root">
    <Navbar :activeSection="activeSection" @navigate="scrollToSection" />
    <Hero :data="heroData" @consult="scrollToSection('contact')" @learn-more="scrollToSection('products')" />
    <About :data="aboutData" />
    <Services :services="servicesData" />
    <Products :products="productsData" />
    <Contact ref="contactRef" :data="contactData" @submit="submitContactForm" />
    <Footer />
    
    <!-- 通知组件 -->
    <Notification 
      v-if="notification.show" 
      :message="notification.message" 
      :type="notification.type"
      @close="notification.show = false"
    />
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue';
import Navbar from './components/Navbar.vue';
import Hero from './components/Hero.vue';
import About from './components/About.vue';
import Services from './components/Services.vue';
import Products from './components/Products.vue';
import Contact from './components/Contact.vue';
import Footer from './components/Footer.vue';
import Notification from './components/Notification.vue';
import { api } from './api';

// 响应式数据
const activeSection = ref('home');
const heroData = ref({});
const aboutData = ref({});
const servicesData = ref([]);
const productsData = ref([]);
const contactData = ref({});
const notification = ref({
  show: false,
  message: '',
  type: 'info'
});
const contactRef = ref(null);

// 显示通知
const showNotification = (message, type = 'info') => {
  notification.value = { show: true, message, type };
  setTimeout(() => {
    notification.value.show = false;
  }, 3000);
};

// 滚动到指定区域
const scrollToSection = (sectionId) => {
  const element = document.getElementById(sectionId);
  if (element) {
    const navbarHeight = window.innerWidth <= 480 ? 60 : 70;
    const elementPosition = element.getBoundingClientRect().top + window.pageYOffset;
    const offsetPosition = elementPosition - navbarHeight;
    
    window.scrollTo({
      top: offsetPosition,
      behavior: 'smooth'
    });
  }
};

// 提交联系表单
const submitContactForm = async (formData) => {
  try {
    await api.submitContactMessage(formData);
    showNotification('感谢您的咨询，我们会尽快与您联系！', 'success');
    // 重置表单
    if (contactRef.value) {
      contactRef.value.resetForm();
    }
  } catch (error) {
    console.error('提交错误:', error);
    showNotification('提交失败，请稍后重试', 'error');
    // 恢复提交按钮状态
    if (contactRef.value) {
      contactRef.value.setSubmitting(false);
    }
  }
};

// 监听滚动更新活动导航
const handleScroll = () => {
  const sections = ['home', 'about', 'services', 'products', 'contact'];
  
  for (const sectionId of sections) {
    const element = document.getElementById(sectionId);
    if (element) {
      const rect = element.getBoundingClientRect();
      if (rect.top <= 200 && rect.bottom >= 200) {
        activeSection.value = sectionId;
        break;
      }
    }
  }
};

// 加载页面数据
const loadPageData = async () => {
  try {
    const [hero, about, services, products, contact] = await Promise.all([
      api.getHero(),
      api.getAbout(),
      api.getServices(),
      api.getProducts(),
      api.getContact()
    ]);
    
    heroData.value = hero;
    aboutData.value = about;
    servicesData.value = services;
    productsData.value = products;
    contactData.value = contact;
  } catch (error) {
    console.error('加载数据失败:', error);
    showNotification('加载数据失败，请刷新页面重试', 'error');
  }
};

onMounted(() => {
  loadPageData();
  window.addEventListener('scroll', handleScroll);
});

onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll);
});
</script>

<style>
#app-root {
  min-height: 100vh;
}
</style>
