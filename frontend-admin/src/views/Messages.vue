<template>
  <div class="messages-page">
    <div class="page-header">
      <div class="header-title">
        <h2>咨询消息</h2>
        <span class="message-count">共 {{ messages.length }} 条消息</span>
      </div>
      <div class="header-actions">
        <el-button @click="loadData" :loading="loading">
          <el-icon><Refresh /></el-icon> 刷新
        </el-button>
      </div>
    </div>

    <div class="page-container">
      <el-table 
        :data="messages" 
        v-loading="loading"
        stripe
        style="width: 100%"
        empty-text="暂无咨询消息"
      >
        <el-table-column type="index" label="#" width="60" />
        
        <el-table-column prop="name" label="姓名" width="120">
          <template #default="{ row }">
            <span class="name-cell">{{ row.name }}</span>
          </template>
        </el-table-column>
        
        <el-table-column prop="phone" label="联系电话" width="140">
          <template #default="{ row }">
            <el-link v-if="row.phone" type="primary" :href="`tel:${row.phone}`">{{ row.phone }}</el-link>
            <span v-else>-</span>
          </template>
        </el-table-column>
        
        <el-table-column prop="email" label="邮箱" width="200">
          <template #default="{ row }">
            <el-link v-if="row.email" type="primary" :href="`mailto:${row.email}`">{{ row.email }}</el-link>
            <span v-else>-</span>
          </template>
        </el-table-column>
        
        <el-table-column prop="message" label="咨询内容" min-width="300">
          <template #default="{ row }">
            <el-tooltip 
              :content="row.message || ''" 
              placement="top"
              :disabled="!row.message || row.message.length < 50"
            >
              <span class="message-content">{{ row.message || '（无内容）' }}</span>
            </el-tooltip>
          </template>
        </el-table-column>
        
        <el-table-column prop="createdAt" label="提交时间" width="180">
          <template #default="{ row }">
            <span class="time-cell">{{ formatTime(row.createdAt) }}</span>
          </template>
        </el-table-column>
        
        <el-table-column label="操作" width="160" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="viewDetail(row)">
              <el-icon><View /></el-icon> 查看
            </el-button>
            <el-button type="danger" link @click="deleteMessage(row)">
              <el-icon><Delete /></el-icon> 删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <!-- 详情弹窗 -->
    <el-dialog
      v-model="dialogVisible"
      title="咨询详情"
      width="600px"
    >
      <div class="message-detail" v-if="currentMessage">
        <div class="detail-row">
          <label>姓名：</label>
          <span>{{ currentMessage.name || '-' }}</span>
        </div>
        <div class="detail-row">
          <label>联系电话：</label>
          <el-link v-if="currentMessage.phone" type="primary" :href="`tel:${currentMessage.phone}`">
            {{ currentMessage.phone }}
          </el-link>
          <span v-else>-</span>
        </div>
        <div class="detail-row">
          <label>邮箱：</label>
          <el-link v-if="currentMessage.email" type="primary" :href="`mailto:${currentMessage.email}`">
            {{ currentMessage.email }}
          </el-link>
          <span v-else>-</span>
        </div>
        <div class="detail-row">
          <label>提交时间：</label>
          <span>{{ formatTime(currentMessage.createdAt) }}</span>
        </div>
        <div class="detail-row message-row">
          <label>咨询内容：</label>
          <div class="message-text">{{ currentMessage.message || '（无内容）' }}</div>
        </div>
      </div>
      <template #footer>
        <el-button @click="dialogVisible = false">关闭</el-button>
       
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Refresh, View, Message, Delete } from '@element-plus/icons-vue'
import axios from 'axios'
import { API_BASE_URL } from '../config'

const loading = ref(false)
const messages = ref([])
const dialogVisible = ref(false)
const currentMessage = ref(null)

// 加载数据
const loadData = async () => {
  loading.value = true
  try {
    const response = await axios.get(`${API_BASE_URL}/contact-messages`)
    messages.value = response.data
  } catch (error) {
    ElMessage.error('加载数据失败: ' + error.message)
  } finally {
    loading.value = false
  }
}

// 格式化时间
const formatTime = (timeStr) => {
  if (!timeStr) return '-'
  const date = new Date(timeStr)
  return date.toLocaleString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  })
}

// 查看详情
const viewDetail = (row) => {
  currentMessage.value = row
  dialogVisible.value = true
}


// 删除消息
const deleteMessage = (row) => {
  ElMessageBox.confirm(
    `确定要删除 "${row.name}" 的咨询消息吗？`,
    '确认删除',
    {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    }
  ).then(async () => {
    try {
      await axios.delete(`${API_BASE_URL}/contact-messages/${row.id}`)
      ElMessage.success('删除成功')
      loadData()
    } catch (error) {
      ElMessage.error('删除失败: ' + error.message)
    }
  }).catch(() => {})
}

onMounted(() => {
  loadData()
})
</script>

<style lang="less" scoped>
.messages-page {
  .page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20px;

    .header-title {
      display: flex;
      align-items: center;
      gap: 16px;

      h2 {
        margin: 0;
        font-size: 20px;
        color: #333;
      }

      .message-count {
        font-size: 14px;
        color: #999;
        background: #f5f5f5;
        padding: 4px 12px;
        border-radius: 4px;
      }
    }
  }

  .page-container {
    background: white;
    border-radius: 8px;
    padding: 20px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  }

  .name-cell {
    font-weight: 500;
    color: #333;
  }

  .message-content {
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
    text-overflow: ellipsis;
    color: #666;
    line-height: 1.5;
  }

  .time-cell {
    color: #999;
    font-size: 13px;
  }
}

.message-detail {
  .detail-row {
    display: flex;
    margin-bottom: 16px;
    
    label {
      width: 80px;
      color: #999;
      flex-shrink: 0;
    }

    span {
      color: #333;
    }

    &.message-row {
      flex-direction: column;
      
      label {
        margin-bottom: 8px;
      }

      .message-text {
        background: #f5f7fa;
        padding: 16px;
        border-radius: 8px;
        color: #333;
        line-height: 1.8;
        white-space: pre-wrap;
        word-break: break-word;
      }
    }
  }
}
</style>
