<template>
  <Teleport to="body">
    <Transition name="slide">
      <div 
        v-if="show" 
        class="notification" 
        :class="`notification-${type}`"
        @click="$emit('close')"
      >
        <span class="notification-icon">{{ icon }}</span>
        <span class="notification-message">{{ message }}</span>
      </div>
    </Transition>
  </Teleport>
</template>

<script setup>
import { computed } from 'vue';

const props = defineProps({
  message: {
    type: String,
    required: true
  },
  type: {
    type: String,
    default: 'info',
    validator: (value) => ['success', 'error', 'info', 'warning'].includes(value)
  },
  show: {
    type: Boolean,
    default: true
  }
});

defineEmits(['close']);

const icon = computed(() => {
  const icons = {
    success: '✓',
    error: '✕',
    warning: '⚠',
    info: 'ℹ'
  };
  return icons[props.type] || icons.info;
});
</script>

<style scoped>
.notification {
  position: fixed;
  top: 20px;
  right: 20px;
  padding: 16px 24px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  z-index: 9999;
  display: flex;
  align-items: center;
  gap: 12px;
  cursor: pointer;
  font-weight: 500;
  max-width: 400px;
}

.notification-success {
  background: #10B981;
  color: white;
}

.notification-error {
  background: #EF4444;
  color: white;
}

.notification-warning {
  background: #F59E0B;
  color: white;
}

.notification-info {
  background: #3B82F6;
  color: white;
}

.notification-icon {
  font-size: 18px;
  font-weight: bold;
}

.notification-message {
  flex: 1;
}

/* 过渡动画 */
.slide-enter-active,
.slide-leave-active {
  transition: all 0.3s ease-out;
}

.slide-enter-from {
  transform: translateX(400px);
  opacity: 0;
}

.slide-leave-to {
  transform: translateX(400px);
  opacity: 0;
}
</style>
