import { createApp } from 'vue';
import App from './App.vue';
import './styles/main.css';

const app = createApp(App);

// 全局错误处理
app.config.errorHandler = (err, instance, info) => {
  console.error('Vue Error:', err);
  console.error('Component:', instance);
  console.error('Info:', info);
};

app.mount('#app');
