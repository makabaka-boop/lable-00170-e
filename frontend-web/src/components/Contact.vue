<template>
  <section id="contact" class="contact">
    <div class="container">
      <div class="section-header">
        <h2>联系我们</h2>
        <p>欢迎咨询，我们随时准备为您服务</p>
      </div>
      <div class="contact-content">
        <div class="contact-info">
          <div class="info-item">
            <div class="info-icon">📍</div>
            <div>
              <h4>公司地址</h4>
              <p>{{ data.address || '四川省成都市高新区' }}</p>
            </div>
          </div>
          <div class="info-item">
            <div class="info-icon">📞</div>
            <div>
              <h4>联系电话</h4>
              <p>{{ data.phone || '+86 (028) 1234-5678' }}</p>
            </div>
          </div>
          <div class="info-item">
            <div class="info-icon">✉️</div>
            <div>
              <h4>电子邮箱</h4>
              <p>{{ data.email || 'info@fulkang.com' }}</p>
            </div>
          </div>
          <div class="info-item">
            <div class="info-icon">🕐</div>
            <div>
              <h4>工作时间</h4>
              <p>{{ data.workTime || '周一至周五 9:00-18:00' }}</p>
            </div>
          </div>
        </div>
        <form class="contact-form" @submit.prevent="handleSubmit">
          <div class="form-group">
            <input 
              v-model="form.name" 
              type="text" 
              placeholder="您的姓名" 
              :class="{ 'input-error': errors.name }"
            />
            <span v-if="errors.name" class="error-msg">{{ errors.name }}</span>
          </div>
          <div class="form-group">
            <input 
              v-model="form.email" 
              type="email" 
              placeholder="您的邮箱" 
              :class="{ 'input-error': errors.email }"
            />
            <span v-if="errors.email" class="error-msg">{{ errors.email }}</span>
          </div>
          <div class="form-group">
            <input 
              v-model="form.phone" 
              type="tel" 
              placeholder="联系电话（11位手机号）" 
              :class="{ 'input-error': errors.phone }"
            />
            <span v-if="errors.phone" class="error-msg">{{ errors.phone }}</span>
          </div>
          <div class="form-group">
            <textarea 
              v-model="form.message" 
              placeholder="咨询内容" 
              rows="5" 
              :class="{ 'input-error': errors.message }"
            ></textarea>
            <span v-if="errors.message" class="error-msg">{{ errors.message }}</span>
          </div>
          <button type="submit" class="btn btn-primary" :disabled="submitting">
            {{ submitting ? '提交中...' : '发送咨询' }}
          </button>
        </form>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, reactive } from 'vue';

const props = defineProps({
  data: {
    type: Object,
    default: () => ({})
  }
});

const emit = defineEmits(['submit']);

const form = reactive({
  name: '',
  email: '',
  phone: '',
  message: ''
});

const submitting = ref(false);
const errors = ref({});

const validateForm = () => {
  errors.value = {};
  let valid = true;

  const name = form.name.trim();
  if (!name) {
    errors.value.name = '请输入您的姓名';
    valid = false;
  }

  const email = form.email.trim();
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!email) {
    errors.value.email = '请输入您的邮箱';
    valid = false;
  } else if (!emailRegex.test(email)) {
    errors.value.email = '请输入正确的邮箱地址';
    valid = false;
  }

  const phone = form.phone.trim();
  const phoneRegex = /^1[3-9]\d{9}$/;
  if (!phone) {
    errors.value.phone = '请输入您的手机号码';
    valid = false;
  } else if (!phoneRegex.test(phone)) {
    errors.value.phone = '请输入正确的手机号码';
    valid = false;
  }

  const message = form.message.trim();
  if (!message) {
    errors.value.message = '请输入咨询内容';
    valid = false;
  }

  return valid;
};

const handleSubmit = async () => {
  if (!validateForm()) {
    return;
  }

  submitting.value = true;

  emit('submit', {
    name: form.name.trim(),
    email: form.email.trim(),
    phone: form.phone.trim(),
    message: form.message.trim()
  });
};

// 提供重置表单的方法给父组件调用
const resetForm = () => {
  form.name = '';
  form.email = '';
  form.phone = '';
  form.message = '';
  submitting.value = false;
};

// 设置提交状态
const setSubmitting = (value) => {
  submitting.value = value;
};

// 暴露方法给父组件
defineExpose({
  resetForm,
  setSubmitting
});
</script>
