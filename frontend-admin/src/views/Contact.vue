<template>
  <div class="contact-page">
    <div class="page-header">
      <div class="header-actions">
        <el-button type="primary" @click="saveChanges" :loading="loading">保存更改</el-button>
      </div>
    </div>

    <div class="page-container">
      <el-form :model="formData" label-width="120px">
        <el-form-item label="公司地址">
          <el-input v-model="formData.address" placeholder="输入公司地址" />
        </el-form-item>

        <el-form-item label="联系电话">
          <el-input v-model="formData.phone" placeholder="输入联系电话" />
        </el-form-item>

        <el-form-item label="电子邮箱">
          <el-input v-model="formData.email" placeholder="输入电子邮箱" />
        </el-form-item>

        <el-form-item label="工作时间">
          <el-input v-model="formData.workTime" placeholder="输入工作时间" />
        </el-form-item>

       
      </el-form>
    </div>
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
  address: '',
  phone: '',
  email: '',
  workTime: '',
  wechat: '',
  qq: '',
  weibo: ''
})

// 加载数据
const loadData = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/contact`)
    const data = response.data
    Object.assign(formData, {
      address: data.address,
      phone: data.phone,
      email: data.email,
      workTime: data.workTime,
      wechat: data.wechat,
      qq: data.qq,
      weibo: data.weibo
    })
    Object.assign(originalData, formData)
  } catch (error) {
    ElMessage.error('加载数据失败: ' + error.message)
  }
}

const saveChanges = async () => {
  loading.value = true
  try {
    await axios.put(`${API_BASE_URL}/contact`, {
      address: formData.address,
      phone: formData.phone,
      email: formData.email,
      workTime: formData.workTime,
      wechat: formData.wechat,
      qq: formData.qq,
      weibo: formData.weibo
    })
    ElMessage.success('联系信息已更新')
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
.contact-page {
  .page-container {
    background: white;
    border-radius: 8px;
    padding: 30px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  }
}
</style>
