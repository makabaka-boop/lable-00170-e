<template>
  <svg viewBox="0 0 500 500" fill="none" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <!-- 渐变定义 -->
      <linearGradient id="machineGradient" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" style="stop-color:#0066CC;stop-opacity:0.15" />
        <stop offset="100%" style="stop-color:#00A8E8;stop-opacity:0.1" />
      </linearGradient>
      <radialGradient id="glowGradient" cx="50%" cy="50%">
        <stop offset="0%" style="stop-color:#00A8E8;stop-opacity:0.6" />
        <stop offset="100%" style="stop-color:#0066CC;stop-opacity:0" />
      </radialGradient>
    </defs>
    
    <!-- 背景光晕 -->
    <circle cx="250" cy="250" r="240" fill="url(#glowGradient)" opacity="0.4"/>
    <circle cx="250" cy="250" r="200" fill="#E6F0FF" opacity="0.5"/>
    <circle cx="250" cy="250" r="180" fill="#F0F4F8" opacity="0.8"/>
    
    <!-- 主要设备 - SMT贴片机 -->
    <g class="smt-machine">
      <!-- 机器主体 -->
      <rect x="120" y="150" width="260" height="200" rx="20" fill="url(#machineGradient)" stroke="#0066CC" stroke-width="2.5"/>
      
      <!-- 机器顶部装饰条 -->
      <rect x="130" y="155" width="240" height="8" rx="4" fill="#0066CC" opacity="0.3"/>
      
      <!-- 机器头部 -->
      <rect x="140" y="160" width="220" height="60" rx="10" fill="#0066CC" opacity="0.2" stroke="#0066CC" stroke-width="2"/>
      
      <!-- 控制面板 -->
      <rect x="150" y="170" width="60" height="40" rx="4" fill="#1A1A1A" opacity="0.4" stroke="#0066CC" stroke-width="1"/>
      <circle cx="165" cy="185" r="3" fill="#00FF00" opacity="0.8">
        <animate attributeName="opacity" values="0.3;1;0.3" dur="2s" repeatCount="indefinite"/>
      </circle>
      <circle cx="180" cy="185" r="3" fill="#FFFF00" opacity="0.8">
        <animate attributeName="opacity" values="0.5;1;0.5" dur="1.8s" repeatCount="indefinite"/>
      </circle>
      <circle cx="195" cy="185" r="3" fill="#00A8E8" opacity="0.8">
        <animate attributeName="opacity" values="0.4;1;0.4" dur="1.6s" repeatCount="indefinite"/>
      </circle>
      
      <!-- 贴片头 -->
      <g class="pickup-heads">
        <line x1="180" y1="190" x2="180" y2="200" stroke="#0066CC" stroke-width="1.5" opacity="0.5"/>
        <circle cx="180" cy="200" r="12" fill="#00A8E8" opacity="0.9" stroke="#0066CC" stroke-width="2"/>
        <circle cx="180" cy="200" r="6" fill="#FFFFFF" opacity="0.8"/>
        <circle cx="180" cy="200" r="3" fill="#0066CC"/>
        
        <line x1="250" y1="190" x2="250" y2="200" stroke="#0066CC" stroke-width="1.5" opacity="0.5"/>
        <circle cx="250" cy="200" r="12" fill="#00A8E8" opacity="0.9" stroke="#0066CC" stroke-width="2"/>
        <circle cx="250" cy="200" r="6" fill="#FFFFFF" opacity="0.8"/>
        <circle cx="250" cy="200" r="3" fill="#0066CC"/>
        
        <line x1="320" y1="190" x2="320" y2="200" stroke="#0066CC" stroke-width="1.5" opacity="0.5"/>
        <circle cx="320" cy="200" r="12" fill="#00A8E8" opacity="0.9" stroke="#0066CC" stroke-width="2"/>
        <circle cx="320" cy="200" r="6" fill="#FFFFFF" opacity="0.8"/>
        <circle cx="320" cy="200" r="3" fill="#0066CC"/>
      </g>
      
      <!-- 机器中部装饰 -->
      <rect x="150" y="230" width="200" height="4" rx="2" fill="#0066CC" opacity="0.2"/>
      
      <!-- 传送带上的PCB -->
      <g class="pcb-boards">
        <g class="pcb-1">
          <rect x="160" y="248" width="40" height="14" rx="2" fill="#1A1A1A" opacity="0.4" stroke="#0066CC" stroke-width="1"/>
          <rect x="168" y="252" width="6" height="6" rx="1" fill="#00A8E8" opacity="0.8"/>
          <rect x="178" y="252" width="6" height="6" rx="1" fill="#00A8E8" opacity="0.8"/>
          <circle cx="188" cy="255" r="2" fill="#FF6B6B" opacity="0.8"/>
          <circle cx="195" cy="255" r="2" fill="#FF6B6B" opacity="0.8"/>
        </g>
        
        <g class="pcb-2">
          <rect x="220" y="248" width="40" height="14" rx="2" fill="#1A1A1A" opacity="0.4" stroke="#0066CC" stroke-width="1"/>
          <rect x="228" y="252" width="6" height="6" rx="1" fill="#00A8E8" opacity="0.8"/>
          <rect x="238" y="252" width="6" height="6" rx="1" fill="#00A8E8" opacity="0.8"/>
          <rect x="248" y="252" width="8" height="6" rx="1" fill="#0066CC" opacity="0.6"/>
        </g>
        
        <g class="pcb-3">
          <rect x="280" y="248" width="40" height="14" rx="2" fill="#1A1A1A" opacity="0.4" stroke="#0066CC" stroke-width="1"/>
          <circle cx="288" cy="255" r="2.5" fill="#FF6B6B" opacity="0.8"/>
          <circle cx="298" cy="255" r="2.5" fill="#FF6B6B" opacity="0.8"/>
          <rect x="308" y="252" width="6" height="6" rx="1" fill="#00A8E8" opacity="0.8"/>
        </g>
      </g>
      
      <!-- 机器侧边细节 -->
      <rect x="120" y="180" width="8" height="60" rx="2" fill="#0066CC" opacity="0.3"/>
      <rect x="372" y="180" width="8" height="60" rx="2" fill="#0066CC" opacity="0.3"/>
      
      <!-- 机器底座 -->
      <rect x="130" y="320" width="240" height="20" rx="5" fill="#0066CC" opacity="0.2" stroke="#0066CC" stroke-width="2"/>
      <rect x="135" y="325" width="230" height="3" rx="1.5" fill="#0066CC" opacity="0.3"/>
      
      <!-- 底座支撑 -->
      <rect x="140" y="340" width="12" height="8" rx="2" fill="#0066CC" opacity="0.4"/>
      <rect x="348" y="340" width="12" height="8" rx="2" fill="#0066CC" opacity="0.4"/>
    </g>
    
    <!-- 质量检测图标 -->
    <g class="quality-check" transform="translate(80, 80)">
      <circle cx="0" cy="0" r="40" fill="#E6F0FF" stroke="#0066CC" stroke-width="2.5" opacity="0.9"/>
      <circle cx="0" cy="0" r="30" fill="#FFFFFF" opacity="0.8"/>
      <path d="M-12 -2L-4 6L12 -8" stroke="#0066CC" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
      <circle cx="0" cy="0" r="45" fill="none" stroke="#00A8E8" stroke-width="1" opacity="0.3">
        <animate attributeName="r" values="40;45;40" dur="2s" repeatCount="indefinite"/>
      </circle>
    </g>
    
    <!-- 速度指示 -->
    <g class="speed-indicator" transform="translate(420, 100)">
      <circle cx="0" cy="0" r="35" fill="#E6F0FF" stroke="#00A8E8" stroke-width="2.5"/>
      <circle cx="0" cy="0" r="25" fill="#FFFFFF" opacity="0.9"/>
      <g transform="rotate(45 0 0)">
        <path d="M0 -18L3 0L0 18L-3 0Z" fill="#00A8E8" opacity="0.9"/>
        <circle cx="0" cy="0" r="3" fill="#00A8E8"/>
      </g>
      <line x1="0" y1="-25" x2="0" y2="-30" stroke="#00A8E8" stroke-width="1.5"/>
      <line x1="18" y1="-18" x2="21" y2="-21" stroke="#00A8E8" stroke-width="1"/>
      <line x1="25" y1="0" x2="30" y2="0" stroke="#00A8E8" stroke-width="1"/>
    </g>
    
    <!-- 精度指示 -->
    <g class="precision-indicator" transform="translate(420, 380)">
      <circle cx="0" cy="0" r="35" fill="#E6F0FF" stroke="#0066CC" stroke-width="2.5"/>
      <circle cx="0" cy="0" r="25" fill="#FFFFFF" opacity="0.9"/>
      <circle cx="0" cy="0" r="22" fill="none" stroke="#0066CC" stroke-width="1.5" opacity="0.4"/>
      <circle cx="0" cy="0" r="15" fill="none" stroke="#0066CC" stroke-width="1.5" opacity="0.5"/>
      <circle cx="0" cy="0" r="8" fill="none" stroke="#0066CC" stroke-width="1.5" opacity="0.6"/>
      <circle cx="0" cy="0" r="4" fill="#0066CC"/>
      <line x1="-8" y1="0" x2="8" y2="0" stroke="#0066CC" stroke-width="1.5" opacity="0.6"/>
      <line x1="0" y1="-8" x2="0" y2="8" stroke="#0066CC" stroke-width="1.5" opacity="0.6"/>
    </g>
    
    <!-- 数据流动画 -->
    <g class="data-flow" opacity="0.7">
      <path d="M100 250Q150 200 200 250" stroke="#00A8E8" stroke-width="2.5" fill="none" stroke-dasharray="6,4">
        <animate attributeName="stroke-dashoffset" values="0;-10" dur="2s" repeatCount="indefinite"/>
      </path>
      <path d="M300 250Q350 200 400 250" stroke="#00A8E8" stroke-width="2.5" fill="none" stroke-dasharray="6,4">
        <animate attributeName="stroke-dashoffset" values="0;-10" dur="2s" repeatCount="indefinite"/>
      </path>
    </g>
    
    <!-- 装饰粒子 -->
    <g class="decorative-particles" opacity="0.4">
      <circle cx="100" cy="100" r="4" fill="#0066CC">
        <animate attributeName="opacity" values="0.2;0.8;0.2" dur="2s" repeatCount="indefinite"/>
      </circle>
      <circle cx="400" cy="150" r="3" fill="#00A8E8">
        <animate attributeName="opacity" values="0.3;0.9;0.3" dur="2.5s" repeatCount="indefinite"/>
      </circle>
      <circle cx="120" cy="400" r="4" fill="#0066CC">
        <animate attributeName="opacity" values="0.2;0.8;0.2" dur="1.8s" repeatCount="indefinite"/>
      </circle>
      <circle cx="380" cy="420" r="3" fill="#00A8E8">
        <animate attributeName="opacity" values="0.3;0.9;0.3" dur="2.2s" repeatCount="indefinite"/>
      </circle>
    </g>
    
    <!-- 光效 -->
    <g class="light-effects" opacity="0.3">
      <circle cx="250" cy="200" r="80" fill="url(#glowGradient)"/>
      <circle cx="180" cy="200" r="25" fill="#00A8E8" opacity="0.2">
        <animate attributeName="r" values="20;25;20" dur="2s" repeatCount="indefinite"/>
      </circle>
      <circle cx="250" cy="200" r="25" fill="#00A8E8" opacity="0.2">
        <animate attributeName="r" values="20;25;20" dur="2.2s" repeatCount="indefinite"/>
      </circle>
      <circle cx="320" cy="200" r="25" fill="#00A8E8" opacity="0.2">
        <animate attributeName="r" values="20;25;20" dur="1.8s" repeatCount="indefinite"/>
      </circle>
    </g>
  </svg>
</template>
