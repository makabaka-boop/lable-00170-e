<template>
  <div class="about-page">
    <div class="page-header">
      <div class="header-actions">
        <el-button type="primary" @click="saveChanges" :loading="loading">保存更改</el-button>
      </div>
    </div>

    <el-row :gutter="20">
      <el-col :xs="24" :md="16">
        <div class="page-container">
          <el-form :model="formData" label-width="120px">
            <el-form-item label="公司简介">
              <el-input v-model="formData.intro" type="textarea" rows="4" placeholder="输入公司简介" />
            </el-form-item>

            <el-divider />

            <h3 style="margin-bottom: 20px;">关键数据</h3>

            <el-form-item label="行业经验">
              <el-input v-model="formData.experience" placeholder="例如: 15+" />
            </el-form-item>

            <el-form-item label="合作客户">
              <el-input v-model="formData.clients" placeholder="例如: 500+" />
            </el-form-item>

            <el-form-item label="产品合格率">
              <el-input v-model="formData.qualityRate" placeholder="例如: 99.8%" />
            </el-form-item>

            <el-form-item label="快速响应">
              <el-input v-model="formData.responseTime" placeholder="例如: 24h" />
            </el-form-item>

            <el-divider />

            <h3 style="margin-bottom: 20px;">媒体设置</h3>

            <el-form-item label="上传媒体">
              <el-upload
                :action="`${API_BASE_URL}/upload`"
                :on-success="handleUploadSuccess"
                :on-error="handleUploadError"
                :show-file-list="false"
                accept="image/*,video/*"
                :before-upload="beforeUpload"
              >
                <el-button type="primary">选择图片或视频</el-button>
                <template #tip>
                  <div style="color: #909399; margin-top: 8px;">
                    支持图片（jpg、png、gif、webp）和视频（mp4、webm、ogg、mov）格式，单个文件不超过 16MB
                  </div>
                </template>
              </el-upload>
            </el-form-item>

          </el-form>
        </div>
      </el-col>

      <el-col :xs="24" :md="8">
        <div class="page-container preview-panel">
          <h3 style="margin-bottom: 20px;">媒体预览</h3>
          <div class="preview-media">
            <!-- 图片预览 -->
            <img 
              v-if="formData.mediaType === 'image' && formData.mediaUrl" 
              :src="formData.mediaUrl" 
              alt="预览图片" 
              style="width: 100%; border-radius: 8px;"
              @error="handleImageError"
              @load="handleImageLoad"
            >
            <!-- 视频预览 -->
            <video 
              v-else-if="formData.mediaType === 'video' && formData.mediaUrl"
              :src="formData.mediaUrl"
              controls
              style="width: 100%; border-radius: 8px; max-height: 400px;"
              @error="handleVideoError"
            >
              您的浏览器不支持视频播放
            </video>
            <!-- 空状态 -->
            <div v-else style="color: #909399; text-align: center; padding: 40px 20px;">
              暂无媒体文件
            </div>
            <!-- 错误提示 -->
            <div v-if="mediaError" style="color: #f56c6c; text-align: center; padding: 20px;">
              {{ mediaError }}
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
const mediaError = ref('')

const formData = reactive({
  intro: '',
  experience: '',
  clients: '',
  qualityRate: '',
  responseTime: '',
  mediaType: 'image',
  mediaUrl: '',
  imageUrl: '' // 保持向后兼容
})

// 加载数据
const loadData = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/about`)
    const data = response.data
    
    // 获取媒体URL
    const mediaUrl = data.mediaUrl || data.imageUrl || ''
    
    // 如果没有 mediaType，根据 URL 自动检测
    let mediaType = data.mediaType
    if (!mediaType && mediaUrl) {
      mediaType = getMediaTypeFromUrl(mediaUrl)
    }
    if (!mediaType) {
      mediaType = 'image' // 默认值
    }
    
    Object.assign(formData, {
      intro: data.intro,
      experience: data.experience,
      clients: data.clients,
      qualityRate: data.qualityRate,
      responseTime: data.responseTime,
      mediaType: mediaType,
      mediaUrl: mediaUrl,
      imageUrl: mediaUrl // 保持向后兼容
    })
    Object.assign(originalData, formData)
  } catch (error) {
    ElMessage.error('加载数据失败: ' + error.message)
  }
}

// 上传前验证
const beforeUpload = (file) => {
  const isImageType = file.type.startsWith('image/')
  const isVideoType = file.type.startsWith('video/')
  const isLt16M = file.size / 1024 / 1024 < 16
  
  // 检查文件类型
  if (!isImageType && !isVideoType) {
    ElMessage.error('只能上传图片或视频文件!')
    return false
  }
  
  // 检查文件大小
  if (!isLt16M) {
    ElMessage.error('文件大小不能超过 16MB!')
    return false
  }
  
  // 根据文件类型自动设置媒体类型
  formData.mediaType = isImageType ? 'image' : 'video'
  
  return true
}

// 根据文件扩展名判断媒体类型
const getMediaTypeFromUrl = (url) => {
  const videoExtensions = ['.mp4', '.webm', '.ogg', '.mov', '.avi', '.mkv']
  const imageExtensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.bmp']
  const lowerUrl = url.toLowerCase()
  
  // 检查视频扩展名
  if (videoExtensions.some(ext => lowerUrl.includes(ext))) {
    return 'video'
  }
  // 检查图片扩展名
  if (imageExtensions.some(ext => lowerUrl.includes(ext))) {
    return 'image'
  }
  // 默认返回图片
  return 'image'
}

// 处理上传成功
const handleUploadSuccess = (response) => {
  console.log('上传响应:', response)
  if (response.url) {
    // 构建完整的媒体 URL
    let mediaUrl = response.url
    
    // 如果 response.url 已经是完整 URL，直接使用
    if (mediaUrl.startsWith('http://') || mediaUrl.startsWith('https://')) {
      // 已经是完整URL，直接使用
    } else {
      // 从 API_BASE_URL 提取基础 URL
      // API_BASE_URL 格式: http://localhost:5001/api
      // 需要提取: http://localhost:5001
      const baseUrl = API_BASE_URL.replace('/api', '').replace(/\/$/, '')
      // response.url 格式: /uploads/filename.jpg
      mediaUrl = `${baseUrl}${mediaUrl.startsWith('/') ? '' : '/'}${mediaUrl}`
    }
    
    // 根据后端返回的类型或文件扩展名自动判断媒体类型
    const detectedType = response.type || getMediaTypeFromUrl(mediaUrl)
    
    // 更新媒体类型（beforeUpload 已经设置，这里确保一致性）
    // 如果类型不一致，说明可能是从URL检测到的，需要更新
    if (detectedType !== formData.mediaType) {
      formData.mediaType = detectedType
    }
    
    // 更新媒体URL
    formData.mediaUrl = mediaUrl
    formData.imageUrl = mediaUrl // 保持向后兼容
    
    // 清除之前的错误状态
    mediaError.value = ''
    
    console.log('构建的媒体URL:', mediaUrl)
    console.log('媒体类型:', formData.mediaType)
    
    // 只显示一次成功提示
    const mediaTypeName = formData.mediaType === 'image' ? '图片' : '视频'
    ElMessage.success(`${mediaTypeName}上传成功`)
    
    // 对于图片，静默验证是否可以加载（不显示额外提示）
    if (formData.mediaType === 'image') {
      const img = new Image()
      img.onload = () => {
        // 图片加载成功，清除错误状态
        mediaError.value = ''
      }
      img.onerror = () => {
        // 图片加载失败，只设置错误状态，不显示额外提示
        mediaError.value = '图片加载失败，请检查URL是否正确'
        console.warn('图片加载失败:', mediaUrl)
      }
      img.src = mediaUrl
    }
    // 视频由浏览器自动加载，不需要额外验证
  } else {
    ElMessage.error('上传失败: ' + (response.error || '未知错误'))
  }
}

// 处理上传错误
const handleUploadError = (error) => {
  ElMessage.error('上传失败: ' + error.message)
}

// 处理媒体类型变化（已移除手动选择，保留函数以防其他地方调用）
const handleMediaTypeChange = (value) => {
  // 切换媒体类型时，清除错误状态
  mediaError.value = ''
}

// 处理图片加载错误
const handleImageError = (event) => {
  console.error('图片加载失败:', formData.mediaUrl)
  // 检查是否是视频文件被当作图片加载
  const detectedType = getMediaTypeFromUrl(formData.mediaUrl)
  if (detectedType === 'video') {
    // 自动切换到视频模式
    formData.mediaType = 'video'
    mediaError.value = ''
    // 不显示提示，因为视频会自动加载
  } else {
    mediaError.value = '图片加载失败，请检查URL是否正确'
    // 只在确实失败时显示错误（避免重复提示）
    if (!mediaError.value.includes('已处理')) {
      console.warn('图片加载失败:', formData.mediaUrl)
    }
  }
}

// 处理图片加载成功
const handleImageLoad = () => {
  mediaError.value = ''
}

// 处理视频加载错误
const handleVideoError = (event) => {
  console.error('视频加载失败:', formData.mediaUrl)
  // 检查是否是图片文件被当作视频加载
  const detectedType = getMediaTypeFromUrl(formData.mediaUrl)
  if (detectedType === 'image') {
    // 自动切换到图片模式（静默切换，不显示提示，避免重复）
    formData.mediaType = 'image'
    mediaError.value = ''
    // 不显示提示，因为图片会自动加载
  } else {
    // 真正的视频加载失败
    mediaError.value = '视频加载失败，请检查URL是否正确或文件格式是否支持'
    // 只在确实失败时显示错误（避免重复提示）
    console.warn('视频加载失败:', formData.mediaUrl)
  }
}

// 预览媒体
const previewMedia = () => {
  if (!formData.mediaUrl) {
    ElMessage.warning('请先输入或上传媒体URL')
    return
  }
  // 预览功能已在模板中实现，这里可以添加额外的预览逻辑
  mediaError.value = '' // 清除之前的错误
}

const saveChanges = async () => {
  loading.value = true
  try {
    // 准备提交的数据
    const submitData = {
      intro: formData.intro,
      experience: formData.experience,
      clients: formData.clients,
      qualityRate: formData.qualityRate,
      responseTime: formData.responseTime,
      mediaType: formData.mediaType,
      mediaUrl: formData.mediaUrl,
      // 保持向后兼容
      imageUrl: formData.mediaUrl
    }
    
    await axios.put(`${API_BASE_URL}/about`, submitData)
    ElMessage.success('关于我们已更新')
    Object.assign(originalData, formData)
  } catch (error) {
    ElMessage.error('保存失败: ' + error.message)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadData()
})
</script>

<style lang="less" scoped>
.about-page {
  .page-container {
    background: white;
    border-radius: 8px;
    padding: 30px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  }

  .preview-panel {
    position: sticky;
    top: 30px;

    .preview-media {
      background: #F0F4F8;
      border-radius: 8px;
      padding: 20px;
      min-height: 300px;
      display: flex;
      align-items: center;
      justify-content: center;

      img {
        max-width: 100%;
        max-height: 400px;
        object-fit: contain;
      }

      video {
        max-width: 100%;
        max-height: 400px;
        background: #000;
      }
    }
  }
}
</style>
