<template>
  <div class="products-page">
    <div class="page-header">
      <div class="header-actions">
        <el-button type="primary" @click="addProduct">+ 添加产品</el-button>
      </div>
    </div>

    <div class="page-container">
      <el-table :data="products" stripe style="width: 100%">
        <el-table-column prop="id" label="ID" width="60" />
        <el-table-column prop="name" label="产品名称" />
        <el-table-column prop="description" label="描述" show-overflow-tooltip />
        <el-table-column label="操作" width="150" align="center">
          <template #default="{ row }">
            <el-button link type="primary" @click="editProduct(row)">编辑</el-button>
            <el-button link type="danger" @click="deleteProduct(row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <!-- 编辑对话框 -->
    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑产品' : '添加产品'" width="700px">
      <el-row :gutter="20">
        <el-col :xs="24" :md="14">
          <el-form :model="currentProduct" label-width="100px">
            <el-form-item label="产品名称">
              <el-input v-model="currentProduct.name" placeholder="输入产品名称" />
            </el-form-item>
            <el-form-item label="产品描述">
              <el-input v-model="currentProduct.description" type="textarea" rows="4" placeholder="输入产品描述" />
            </el-form-item>
            <el-form-item label="上传图片">
              <el-upload
                :action="`${API_BASE_URL}/upload`"
                :on-success="handleUploadSuccess"
                :on-error="handleUploadError"
                :show-file-list="false"
                accept="image/*"
              >
                <el-button type="primary">选择图片</el-button>
                <template #tip>
                  <div style="color: #909399; margin-top: 8px;">
                    支持 jpg、png、gif、webp 格式，单个文件不超过 16MB
                  </div>
                </template>
              </el-upload>
            </el-form-item>
          </el-form>
        </el-col>
        <el-col :xs="24" :md="10">
          <div style="background: #F0F4F8; border-radius: 8px; padding: 20px; min-height: 300px; display: flex; align-items: center; justify-content: center;">
            <div v-if="currentProduct.imageUrl" style="width: 100%;">
              <img :src="currentProduct.imageUrl" alt="产品图片" style="width: 100%; border-radius: 8px;">
            </div>
            <div v-else style="color: #909399; text-align: center;">
              暂无图片
            </div>
          </div>
        </el-col>
      </el-row>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveProduct" :loading="loading">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import axios from 'axios'
import { API_BASE_URL } from '../config'

const products = ref([])
const dialogVisible = ref(false)
const isEdit = ref(false)
const loading = ref(false)
const currentProduct = reactive({ id: null, name: '', description: '', imageUrl: '' })

// 加载产品列表
const loadProducts = async () => {
  try {
    const response = await axios.get(`${API_BASE_URL}/products`)
    products.value = response.data
  } catch (error) {
    ElMessage.error('加载产品失败: ' + error.message)
  }
}

const addProduct = () => {
  isEdit.value = false
  currentProduct.id = null
  currentProduct.name = ''
  currentProduct.description = ''
  currentProduct.imageUrl = ''
  dialogVisible.value = true
}

const editProduct = (row) => {
  isEdit.value = true
  currentProduct.id = row.id
  currentProduct.name = row.name
  currentProduct.description = row.description
  currentProduct.imageUrl = row.imageUrl
  dialogVisible.value = true
}

// 处理上传成功
const handleUploadSuccess = (response) => {
  if (response.url) {
    const baseUrl = API_BASE_URL.replace('/api', '')
    currentProduct.imageUrl = `${baseUrl}${response.url}`
    ElMessage.success('图片上传成功')
  } else {
    ElMessage.error('上传失败: ' + (response.error || '未知错误'))
  }
}

// 处理上传错误
const handleUploadError = (error) => {
  ElMessage.error('上传失败: ' + error.message)
}

const saveProduct = async () => {
  if (!currentProduct.name || !currentProduct.description) {
    ElMessage.warning('请填写所有必填项')
    return
  }

  loading.value = true
  try {
    if (isEdit.value) {
      await axios.put(`${API_BASE_URL}/products/${currentProduct.id}`, {
        name: currentProduct.name,
        description: currentProduct.description,
        imageUrl: currentProduct.imageUrl
      })
      ElMessage.success('产品已更新')
    } else {
      await axios.post(`${API_BASE_URL}/products`, {
        name: currentProduct.name,
        description: currentProduct.description,
        imageUrl: currentProduct.imageUrl
      })
      ElMessage.success('产品已添加')
    }
    dialogVisible.value = false
    await loadProducts()
  } catch (error) {
    ElMessage.error('保存失败: ' + error.message)
  } finally {
    loading.value = false
  }
}

const deleteProduct = (id) => {
  ElMessageBox.confirm('确定删除此产品吗？', '警告', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    try {
      await axios.delete(`${API_BASE_URL}/products/${id}`)
      ElMessage.success('产品已删除')
      await loadProducts()
    } catch (error) {
      ElMessage.error('删除失败: ' + error.message)
    }
  }).catch(() => {})
}

onMounted(() => {
  loadProducts()
})
</script>

<style lang="less" scoped>
.products-page {
  .page-container {
    background: white;
    border-radius: 8px;
    padding: 20px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  }
}
</style>
