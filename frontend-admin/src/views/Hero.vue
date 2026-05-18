<template>
  <div class="hero-page">
    <div class="page-header">
      <div class="header-actions">
        <el-button type="primary" @click="saveChanges" :loading="loading">保存更改</el-button>
      </div>
    </div>

    <el-row :gutter="20">
      <el-col :xs="24" :md="16">
        <div class="page-container">
          <el-form :model="formData" label-width="120px">
            <el-form-item label="主标题">
              <el-input v-model="formData.title" placeholder="输入主标题" />
            </el-form-item>

            <el-form-item label="副标题">
              <el-input v-model="formData.subtitle" type="textarea" rows="3" placeholder="输入副标题" />
            </el-form-item>

            <el-form-item label="徽章文本">
              <el-input v-model="formData.badge" placeholder="输入徽章文本" />
            </el-form-item>

            <el-form-item label="按钮1文本">
              <el-input v-model="formData.button1Text" placeholder="输入按钮1文本" />
            </el-form-item>

            <el-form-item label="按钮2文本">
              <el-input v-model="formData.button2Text" placeholder="输入按钮2文本" />
            </el-form-item>

            <el-divider />

            <h3 style="margin-bottom: 20px;">统计数据</h3>

            <el-form-item label="经验年数">
              <el-input v-model="formData.stat1Value" placeholder="输入数值" />
            </el-form-item>

            <el-form-item label="合作客户">
              <el-input v-model="formData.stat2Value" placeholder="输入数值" />
            </el-form-item>

            <el-form-item label="合格率">
              <el-input v-model="formData.stat3Value" placeholder="输入数值" />
            </el-form-item>
          </el-form>
        </div>
      </el-col>

      <el-col :xs="24" :md="8">
        <div class="page-container preview-panel">
          <h3 style="margin-bottom: 20px;">预览</h3>
          <div class="preview-content">
            <div class="preview-title">{{ formData.title }}</div>
            <div class="preview-subtitle">{{ formData.subtitle }}</div>
            <div class="preview-badge">{{ formData.badge }}</div>
            
            <!-- 统计数据预览 -->
            <div class="preview-stats">
              <div class="preview-stat-item">
                <div class="preview-stat-number">{{ formData.stat1Value }}</div>
                <div class="preview-stat-label">年行业经验</div>
              </div>
              <div class="preview-stat-item">
                <div class="preview-stat-number">{{ formData.stat2Value }}</div>
                <div class="preview-stat-label">合作客户</div>
              </div>
              <div class="preview-stat-item">
                <div class="preview-stat-number">{{ formData.stat3Value }}</div>
                <div class="preview-stat-label">产品合格率</div>
              </div>
            </div>
            
            <div class="preview-buttons">
              <button class="btn-primary">{{ formData.button1Text }}</button>
              <button class="btn-secondary">{{ formData.button2Text }}</button>
            </div>
          </div>
        </div>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import axios from 'axios'
import { API_BASE_URL } from '../config'

const loading = ref(false)
const originalData = reactive({})

const formData = reactive({
  title: '',
  subtitle: '',
  badge: '',
  button1Text: '',
  button2Text: '',
  stat1Value: '',
  stat2Value: '',
  stat3Value: ''
})

// 加载数据
const loadData = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/hero`)
    const data = response.data
    Object.assign(formData, {
      title: data.title,
      subtitle: data.subtitle,
      badge: data.badge,
      button1Text: data.button1Text,
      button2Text: data.button2Text,
      stat1Value: data.stat1Value,
      stat2Value: data.stat2Value,
      stat3Value: data.stat3Value
    })
    Object.assign(originalData, formData)
  } catch (error) {
    ElMessage.error('加载数据失败: ' + error.message)
  }
}

const saveChanges = async () => {
  loading.value = true
  try {
    await axios.put(`${API_BASE_URL}/hero`, formData)
    ElMessage.success('首页Banner已更新')
    Object.assign(originalData, formData)
  } catch (error) {
    ElMessage.error('保存失败: ' + error.message)
  } finally {
    loading.value = false
  }
}

const resetForm = () => {
  Object.assign(formData, originalData)
  ElMessage.info('已重置为上次保存的值')
}

onMounted(() => {
  loadData()
})
</script>

<style lang="less" scoped>
.hero-page {
  .page-container {
    background: white;
    border-radius: 8px;
    padding: 30px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  }

  .preview-panel {
    position: sticky;
    top: 30px;

    .preview-content {
      background: linear-gradient(135deg, #F8F9FA 0%, #E6F0FF 100%);
      border-radius: 8px;
      padding: 20px;
      min-height: 300px;

      .preview-title {
        font-size: 24px;
        font-weight: 700;
        color: #0066CC;
        margin-bottom: 12px;
      }

      .preview-subtitle {
        font-size: 14px;
        color: #666;
        line-height: 1.6;
        margin-bottom: 16px;
      }

      .preview-badge {
        display: inline-block;
        background: rgba(0, 102, 204, 0.1);
        border: 1px solid rgba(0, 102, 204, 0.2);
        padding: 8px 12px;
        border-radius: 20px;
        font-size: 12px;
        color: #0066CC;
        margin-bottom: 16px;
      }

      .preview-stats {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
        margin-bottom: 20px;
        padding: 16px 0;
        border-top: 1px solid rgba(0, 102, 204, 0.1);
        border-bottom: 1px solid rgba(0, 102, 204, 0.1);
      }

      .preview-stat-item {
        text-align: center;
        overflow: hidden;
      }

      .preview-stat-number {
        font-size: 20px;
        font-weight: 800;
        color: #0066CC;
        margin-bottom: 4px;
        line-height: 1.2;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
      }

      .preview-stat-label {
        font-size: 11px;
        color: #666;
        font-weight: 500;
        line-height: 1.2;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
      }

      .preview-buttons {
        display: flex;
        gap: 12px;

        button {
          padding: 10px 20px;
          border: none;
          border-radius: 6px;
          font-size: 14px;
          font-weight: 600;
          cursor: pointer;
          transition: all 0.3s;

          &.btn-primary {
            background: #0066CC;
            color: white;

            &:hover {
              background: #0052A3;
            }
          }

          &.btn-secondary {
            background: white;
            color: #0066CC;
            border: 2px solid #0066CC;

            &:hover {
              background: #E6F0FF;
            }
          }
        }
      }
    }
  }
}
</style>
