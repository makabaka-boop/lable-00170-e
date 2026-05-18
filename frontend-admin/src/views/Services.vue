<template>
  <div class="services-page">
    <div class="page-header">
      <div class="header-actions">
        <el-button type="primary" @click="addService">+ 添加服务</el-button>
      </div>
    </div>

    <div class="page-container">
      <el-table :data="services" stripe style="width: 100%">
        <el-table-column prop="id" label="ID" width="60" />
        <el-table-column prop="title" label="服务名称" />
        <el-table-column prop="description" label="描述" show-overflow-tooltip />
        <el-table-column label="操作" width="150" align="center">
          <template #default="{ row }">
            <el-button link type="primary" @click="editService(row)">编辑</el-button>
            <el-button link type="danger" @click="deleteService(row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <!-- 编辑对话框 -->
    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑服务' : '添加服务'" width="600px">
      <el-form :model="currentService" label-width="100px">
        <el-form-item label="服务名称">
          <el-input v-model="currentService.title" placeholder="输入服务名称" />
        </el-form-item>
        <el-form-item label="服务描述">
          <el-input v-model="currentService.description" type="textarea" rows="4" placeholder="输入服务描述" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveService">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import axios from 'axios'
import { API_BASE_URL } from '../config'

const services = ref([])
const dialogVisible = ref(false)
const isEdit = ref(false)
const loading = ref(false)
const currentService = reactive({ id: null, title: '', description: '' })

// 加载服务列表
const loadServices = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/services`)
    services.value = response.data
  } catch (error) {
    ElMessage.error('加载服务失败: ' + error.message)
  }
}

const addService = () => {
  isEdit.value = false
  currentService.id = null
  currentService.title = ''
  currentService.description = ''
  dialogVisible.value = true
}

const editService = (row) => {
  isEdit.value = true
  currentService.id = row.id
  currentService.title = row.title
  currentService.description = row.description
  dialogVisible.value = true
}

const saveService = async () => {
  if (!currentService.title || !currentService.description) {
    ElMessage.warning('请填写所有必填项')
    return
  }

  loading.value = true
  try {
    if (isEdit.value) {
      await axios.put(`${API_BASE_URL}/services/${currentService.id}`, {
        title: currentService.title,
        description: currentService.description
      })
      ElMessage.success('服务已更新')
    } else {
      await axios.post(`${API_BASE_URL}/services`, {
        title: currentService.title,
        description: currentService.description
      })
      ElMessage.success('服务已添加')
    }
    dialogVisible.value = false
    await loadServices()
  } catch (error) {
    ElMessage.error('保存失败: ' + error.message)
  } finally {
    loading.value = false
  }
}

const deleteService = (id) => {
  ElMessageBox.confirm('确定删除此服务吗？', '警告', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    try {
      await axios.delete(`${API_BASE_URL}/services/${id}`)
      ElMessage.success('服务已删除')
      await loadServices()
    } catch (error) {
      ElMessage.error('删除失败: ' + error.message)
    }
  }).catch(() => {})
}

onMounted(() => {
  loadServices()
})
</script>

<style lang="less" scoped>
.services-page {
  .page-container {
    background: white;
    border-radius: 8px;
    padding: 20px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  }
}
</style>
