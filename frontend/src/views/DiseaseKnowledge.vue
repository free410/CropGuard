<template>
  <div class="knowledge-page">
    <!-- Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <path d="M10 38V14a2 2 0 012-2h24a2 2 0 012 2v24a2 2 0 01-2 2H12l-4 4z" fill="rgba(255,255,255,0.15)" stroke="white" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M16 18h16M16 24h10M16 30h6" stroke="white" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">病害知识库</h1>
          <p class="hero-sub">了解各类农作物病虫害的识别与防治方法</p>
        </div>
        <el-button v-if="isAdmin" class="add-btn" @click="handleCreate">
          <svg viewBox="0 0 20 20" fill="currentColor" width="15" height="15">
            <path fill-rule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clip-rule="evenodd"/>
          </svg>
          新增病害
        </el-button>
      </div>
    </div>

    <!-- 主体玻璃卡片 -->
    <div class="glass-card main-card">
      <!-- 搜索栏 -->
      <div class="filter-section">
        <div class="search-input-wrap">
          <svg class="search-icon" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M8 4a4 4 0 100 8 4 4 0 000-8zM2 8a6 6 0 1110.89 3.476l4.817 4.817a1 1 0 01-1.414 1.414l-4.816-4.816A6 6 0 012 8z" clip-rule="evenodd"/>
          </svg>
          <input v-model="searchForm.keyword" class="search-input" placeholder="搜索病害名称、症状..." @keyup.enter="fetchDiseases" />
        </div>
        <el-select v-model="searchForm.crop_name" placeholder="按作物筛选" clearable style="width:160px" @change="fetchDiseases">
          <el-option v-for="c in crops" :key="c" :label="c" :value="c" />
        </el-select>
        <el-button class="btn-search" @click="fetchDiseases">搜索</el-button>
        <el-button class="btn-reset" @click="resetSearch">重置</el-button>
      </div>

      <!-- 网格 -->
      <div class="grid-section">
        <div v-if="diseases.length > 0" class="disease-grid">
          <div v-for="(d, i) in diseases" :key="d.id" class="disease-card" :style="{ animationDelay: `${i * 50}ms` }">
            <div class="card-img">
              <el-image v-if="d.image_url" :src="d.image_url" fit="cover" class="cimg" />
              <div v-else class="cimg-ph">
                <svg viewBox="0 0 48 48" fill="none">
                  <path d="M24 6C24 6 10 15 10 28C10 36.284 16.268 43 24 43C31.732 43 38 36.284 38 28C38 15 24 6 24 6Z" fill="rgba(16,185,129,0.08)" stroke="rgba(16,185,129,0.2)" stroke-width="1.5"/>
                  <path d="M24 14C24 14 14 22 14 30C14 33.314 18.686 36 24 36C29.314 36 34 33.314 34 30C34 22 24 14 24 14Z" fill="rgba(16,185,129,0.12)"/>
                </svg>
              </div>
              <div class="img-tags">
                <span class="crop-chip">{{ d.crop_name }}</span>
                <span v-if="d.disease_type" class="type-chip">{{ d.disease_type }}</span>
              </div>
            </div>
            <div class="card-body">
              <h3 class="dname">{{ d.disease_name }}</h3>
              <p class="dsymptom">{{ d.symptom }}</p>
              <div class="card-actions">
                <el-button class="btn-view" @click="viewDetail(d)">
                  <svg viewBox="0 0 16 16" fill="currentColor" width="13" height="13">
                    <path d="M8 3C4.5 3 1.5 8 1.5 8s3 5 6.5 5 6.5-5 6.5-5-3-5-6.5-5z"/><circle cx="8" cy="8" r="2"/>
                  </svg>
                  查看详情
                </el-button>
                <div v-if="isAdmin" class="admin-ops">
                  <el-button class="btn-edit" @click="handleEdit(d)">编辑</el-button>
                  <el-button class="btn-del" @click="handleDelete(d.id)">删除</el-button>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div v-else-if="!loading" class="empty-state">
          <div class="empty-animation">
            <svg viewBox="0 0 120 100" fill="none" class="empty-svg">
              <circle cx="60" cy="50" r="45" fill="rgba(16,185,129,0.05)" stroke="rgba(16,185,129,0.12)" stroke-width="1.5" stroke-dasharray="5 3"/>
              <rect x="30" y="25" width="60" height="50" rx="8" fill="rgba(16,185,129,0.06)" stroke="rgba(16,185,129,0.2)" stroke-width="1.5" stroke-dasharray="4 3"/>
              <path d="M44 45h32M44 55h20" stroke="#10b981" stroke-width="1.5" stroke-linecap="round"/>
              <circle cx="90" cy="25" r="8" fill="rgba(16,185,129,0.15)" stroke="#10b981" stroke-width="1"/>
              <path d="M87 25h6M90 22v6" stroke="#10b981" stroke-width="1.5" stroke-linecap="round"/>
            </svg>
          </div>
          <h3 class="empty-title">暂无病害数据</h3>
          <p class="empty-desc">知识库暂无数据，请稍后再试</p>
        </div>
      </div>

      <!-- 分页 -->
      <div v-if="pagination.total > 0" class="pagination-row">
        <span class="pagination-info">共 <strong>{{ pagination.total }}</strong> 条病害知识</span>
        <el-pagination
          v-model:current-page="pagination.page"
          v-model:page-size="pagination.page_size"
          :total="pagination.total"
          :page-sizes="[9, 18, 36]"
          layout="sizes, prev, pager, next"
          @size-change="fetchDiseases"
          @current-change="fetchDiseases"
        />
      </div>
    </div>

    <!-- 详情弹窗 -->
    <el-dialog v-model="detailVisible" title="" width="720px" class="detail-dialog">
      <template #header>
        <div class="dialog-header">
          <div class="dialog-header-icon">
            <svg viewBox="0 0 24 24" fill="none">
              <circle cx="12" cy="12" r="10" fill="rgba(16,185,129,0.1)" stroke="#10b981" stroke-width="1.5"/>
              <path d="M12 7v5m0 3h.01" stroke="#10b981" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </div>
          <div>
            <p class="dialog-title">{{ currentDisease?.disease_name }}</p>
            <p class="dialog-subtitle">{{ currentDisease?.crop_name }} · {{ currentDisease?.disease_type }}</p>
          </div>
        </div>
      </template>
      <div v-if="currentDisease" class="detail-layout">
        <div class="detail-img">
          <el-image v-if="currentDisease.image_url" :src="currentDisease.image_url" fit="cover" class="dim" />
          <div v-else class="dim-ph">
            <svg viewBox="0 0 48 48" fill="none">
              <path d="M24 6C24 6 10 15 10 28C10 36.284 16.268 43 24 43C31.732 43 38 36.284 38 28C38 15 24 6 24 6Z" fill="rgba(16,185,129,0.08)" stroke="rgba(16,185,129,0.2)" stroke-width="1.5"/>
            </svg>
          </div>
        </div>
        <div class="detail-content">
          <div class="detail-section">
            <div class="ds-icon symptom">
              <svg viewBox="0 0 16 16" fill="currentColor"><path fill-rule="evenodd" d="M8 1.5a6.5 6.5 0 100 13 6.5 6.5 0 000-13zM0 8a8 8 0 1116 0A8 8 0 010 8zm9 3a1 1 0 11-2 0 1 1 0 012 0zm-.25-6.25a.75.75 0 00-1.5 0v3.5a.75.75 0 001.5 0v-3.5zM8 11a1 1 0 100-2 1 1 0 000 2z" clip-rule="evenodd"/></svg>
            </div>
            <div>
              <h4 class="ds-title">症状描述</h4>
              <p class="ds-text">{{ currentDisease.symptom || '暂无' }}</p>
            </div>
          </div>
          <div class="detail-section">
            <div class="ds-icon cause">
              <svg viewBox="0 0 16 16" fill="currentColor"><path fill-rule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM9 11a1 1 0 11-2 0 1 1 0 012 0zm-1-6a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clip-rule="evenodd"/></svg>
            </div>
            <div>
              <h4 class="ds-title">发病原因</h4>
              <p class="ds-text">{{ currentDisease.cause || '暂无' }}</p>
            </div>
          </div>
          <div class="detail-section prevent">
            <div class="ds-icon prevent">
              <svg viewBox="0 0 16 16" fill="currentColor"><path fill-rule="evenodd" d="M6.267 3.455a3.066 3.066 0 001.745-.723 3.066 3.066 0 013.976 0 3.066 3.066 0 001.745.723 3.066 3.066 0 012.812 2.812c.051.643.304 1.254.723 1.745a3.066 3.066 0 010 3.976 3.066 3.066 0 00-.723 1.745 3.066 3.066 0 01-2.812 2.812 3.066 3.066 0 00-1.745.723 3.066 3.066 0 01-3.976 0 3.066 3.066 0 00-1.745-.723 3.066 3.066 0 01-2.812-2.812 3.066 3.066 0 00-.723-1.745 3.066 3.066 0 010-3.976 3.066 3.066 0 00.723-1.745 3.066 3.066 0 012.812-2.812zm7.44 5.252a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/></svg>
            </div>
            <div>
              <h4 class="ds-title">防治方法</h4>
              <p class="ds-text">{{ currentDisease.prevention || '暂无' }}</p>
            </div>
          </div>
        </div>
      </div>
      <template #footer>
        <el-button class="btn-dlg-secondary" @click="detailVisible = false">关闭</el-button>
      </template>
    </el-dialog>

    <!-- 编辑弹窗 -->
    <el-dialog v-model="formVisible" :title="isEdit ? '编辑病害' : '新增病害'" width="560px" class="edit-dialog">
      <el-form ref="formRef" :model="form" label-position="top">
        <el-form-item label="作物名称" prop="crop_name" :rules="[{ required: true, message: '请输入作物名称' }]">
          <el-input v-model="form.crop_name" placeholder="如：番茄、黄瓜、水稻" />
        </el-form-item>
        <el-form-item label="病害名称" prop="disease_name" :rules="[{ required: true, message: '请输入病害名称' }]">
          <el-input v-model="form.disease_name" placeholder="如：番茄早疫病" />
        </el-form-item>
        <el-form-item label="病害类型">
          <el-input v-model="form.disease_type" placeholder="如：真菌性、细菌性、病毒性" />
        </el-form-item>
        <el-form-item label="症状描述"><el-input v-model="form.symptom" type="textarea" :rows="3" placeholder="请描述病害症状" /></el-form-item>
        <el-form-item label="发病原因"><el-input v-model="form.cause" type="textarea" :rows="3" placeholder="请描述发病原因" /></el-form-item>
        <el-form-item label="防治方法"><el-input v-model="form.prevention" type="textarea" :rows="3" placeholder="请描述防治方法" /></el-form-item>
        <el-form-item label="示例图片"><el-input v-model="form.image_url" placeholder="请输入图片URL" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="formVisible = false">取消</el-button>
        <el-button type="primary" class="btn-submit" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { diseaseApi, type DiseaseItem } from '@/api/diseaseManage'
import { useUserStore } from '@/stores/user'

const userStore = useUserStore()
const isAdmin = computed(() => userStore.userInfo?.role === 'admin')
const loading = ref(false)
const diseases = ref<DiseaseItem[]>([])
const crops = ref<string[]>([])
const detailVisible = ref(false)
const formVisible = ref(false)
const isEdit = ref(false)
const currentDisease = ref<DiseaseItem | null>(null)
const formRef = ref()
const searchForm = reactive({ keyword: '', crop_name: '' })
const pagination = reactive({ page: 1, page_size: 9, total: 0 })
const form = reactive({ id: 0, crop_name: '', disease_name: '', disease_type: '', symptom: '', cause: '', prevention: '', image_url: '' })

async function fetchDiseases() {
  loading.value = true
  try {
    const res = await diseaseApi.getList({ page: pagination.page, page_size: pagination.page_size, keyword: searchForm.keyword || undefined, crop_name: searchForm.crop_name || undefined })
    diseases.value = res.items; pagination.total = res.total
  } catch { ElMessage.error('获取病害列表失败') }
  finally { loading.value = false }
}

async function fetchCrops() {
  try { const res = await diseaseApi.getAllCrops(); crops.value = res.items } catch {}
}

function resetSearch() { searchForm.keyword = ''; searchForm.crop_name = ''; pagination.page = 1; fetchDiseases() }
function viewDetail(d: DiseaseItem) { currentDisease.value = d; detailVisible.value = true }
function handleCreate() { isEdit.value = false; Object.assign(form, { id: 0, crop_name: '', disease_name: '', disease_type: '', symptom: '', cause: '', prevention: '', image_url: '' }); formVisible.value = true }
function handleEdit(d: DiseaseItem) { isEdit.value = true; Object.assign(form, d); formVisible.value = true }

async function handleSubmit() {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (!valid) return
    try {
      if (isEdit.value) { await diseaseApi.update(form.id, form); ElMessage.success('更新成功') }
      else { await diseaseApi.create(form); ElMessage.success('创建成功') }
      formVisible.value = false; fetchDiseases()
    } catch { ElMessage.error('操作失败') }
  })
}

async function handleDelete(id: number) {
  try { await ElMessageBox.confirm('确定删除这条病害记录吗？', '提示', { type: 'warning' }); await diseaseApi.delete(id); ElMessage.success('删除成功'); fetchDiseases() } catch {}
}

onMounted(() => { fetchDiseases(); fetchCrops() })
</script>

<style scoped>
.knowledge-page { display: flex; flex-direction: column; gap: 20px; padding-bottom: 32px; }

/* ===== Hero ===== */
.hero-section {
  position: relative;
  border-radius: 20px;
  overflow: hidden;
  background: linear-gradient(135deg, #064e3b 0%, #047857 40%, #059669 100%);
}
.hero-bg {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%),
    radial-gradient(ellipse at 20% 80%, rgba(16,185,129,0.3) 0%, transparent 50%);
}
.hero-content {
  position: relative;
  z-index: 1;
  padding: 20px 24px;
  display: flex;
  align-items: center;
  gap: 16px;
}
.hero-icon { flex-shrink: 0; width: 48px; height: 48px; }
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; }
.hero-title { font-size: 20px; font-weight: 800; color: white; margin: 0 0 3px; }
.hero-sub { font-size: 13px; color: rgba(255,255,255,0.65); margin: 0; }
.add-btn {
  height: 38px;
  border-radius: 10px;
  background: rgba(255,255,255,0.15) !important;
  border: 1px solid rgba(255,255,255,0.25) !important;
  color: white !important;
  font-weight: 600;
  font-size: 13px;
  display: flex;
  align-items: center;
  gap: 6px;
  backdrop-filter: blur(4px);
  transition: all 0.2s;
}
.add-btn:hover { background: rgba(255,255,255,0.25) !important; transform: translateY(-1px); }

/* ===== 玻璃卡片 ===== */
.glass-card {
  background: white;
  border-radius: 20px;
  border: 1px solid rgba(241,245,249,0.8);
  box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04);
  overflow: hidden;
}
.main-card { padding: 0; }

/* ===== 搜索区 ===== */
.filter-section {
  padding: 16px 20px;
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
  border-bottom: 1px solid #f1f5f9;
}
.search-input-wrap {
  position: relative;
  display: flex;
  align-items: center;
  flex: 1;
  min-width: 200px;
  max-width: 300px;
}
.search-icon {
  position: absolute;
  left: 12px;
  width: 15px;
  height: 15px;
  color: #94a3b8;
  pointer-events: none;
  z-index: 1;
}
.search-input {
  width: 100%;
  height: 38px;
  padding: 0 12px 0 36px;
  border: 1.5px solid #e2e8f0;
  border-radius: 10px;
  font-size: 13px;
  color: #1e293b;
  background: #f8fafc;
  outline: none;
  transition: all 0.2s;
}
.search-input:focus { border-color: #10b981; background: white; box-shadow: 0 0 0 3px rgba(16,185,129,0.1); }
.search-input::placeholder { color: #94a3b8; }
.btn-search, .btn-reset {
  height: 38px;
  border-radius: 10px;
  font-size: 13px;
  font-weight: 600;
  padding: 0 16px;
}
.btn-search {
  background: linear-gradient(135deg, #10b981, #059669) !important;
  border: none !important;
  color: white !important;
  box-shadow: 0 2px 8px rgba(16,185,129,0.25);
}
.btn-reset {
  border: 1.5px solid #e2e8f0 !important;
  color: #64748b !important;
  background: transparent !important;
}
.btn-reset:hover { border-color: #10b981 !important; color: #10b981 !important; }

/* ===== 网格 ===== */
.grid-section { padding: 20px; }
.disease-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.disease-card {
  background: white;
  border-radius: 16px;
  overflow: hidden;
  border: 1px solid #f1f5f9;
  transition: all 0.3s;
  opacity: 0;
  animation: cardIn 0.4s ease-out forwards;
}
@keyframes cardIn { from { opacity: 0; transform: translateY(12px); } to { opacity: 1; transform: translateY(0); } }
.disease-card:hover { transform: translateY(-4px); box-shadow: 0 12px 32px rgba(0,0,0,0.08); border-color: #10b981; }

.card-img { position: relative; height: 170px; overflow: hidden; background: #f8fafc; }
.cimg { width: 100%; height: 100%; transition: transform 0.4s; }
.disease-card:hover .cimg { transform: scale(1.05); }
.cimg-ph { width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; background: linear-gradient(135deg, #f0fdf4, #d1fae5); }
.cimg-ph svg { width: 64px; height: 64px; opacity: 0.6; }
.img-tags { position: absolute; top: 10px; left: 10px; right: 10px; display: flex; justify-content: space-between; align-items: center; }
.crop-chip { background: rgba(16,185,129,0.9); color: white; padding: 3px 10px; border-radius: 20px; font-size: 11px; font-weight: 600; backdrop-filter: blur(4px); }
.type-chip { background: rgba(255,255,255,0.9); color: #64748b; padding: 3px 8px; border-radius: 20px; font-size: 11px; font-weight: 600; backdrop-filter: blur(4px); }

.card-body { padding: 14px; }
.dname { font-size: 15px; font-weight: 700; color: #0f172a; margin: 0 0 6px; }
.dsymptom { font-size: 13px; color: #94a3b8; line-height: 1.5; margin: 0 0 12px; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.card-actions { display: flex; align-items: center; justify-content: space-between; }
.btn-view {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 12px;
  font-weight: 600;
  color: #10b981;
  background: rgba(16,185,129,0.08);
  border: 1px solid rgba(16,185,129,0.2);
  padding: 5px 12px;
  border-radius: 8px;
  transition: all 0.2s;
}
.btn-view:hover { background: rgba(16,185,129,0.15); }
.admin-ops { display: flex; gap: 4px; }
.btn-edit, .btn-del {
  font-size: 12px;
  font-weight: 600;
  padding: 5px 10px;
  border-radius: 8px;
  background: transparent;
  transition: all 0.2s;
}
.btn-edit { color: #6366f1; border: 1px solid rgba(99,102,241,0.2); }
.btn-edit:hover { background: rgba(99,102,241,0.05); }
.btn-del { color: #ef4444; border: 1px solid rgba(239,68,68,0.2); }
.btn-del:hover { background: rgba(239,68,68,0.05); }

/* ===== 空状态 ===== */
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: 60px 32px;
}
.empty-animation { width: 120px; height: 100px; margin-bottom: 20px; }
.empty-svg { width: 100%; height: 100%; }
.empty-title { font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 8px; }
.empty-desc { font-size: 14px; color: #94a3b8; margin: 0; line-height: 1.6; }

/* ===== 分页 ===== */
.pagination-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 20px;
  border-top: 1px solid #f1f5f9;
}
.pagination-info { font-size: 13px; color: #64748b; }
.pagination-info strong { color: #1e293b; font-weight: 700; }

/* ===== 详情弹窗 ===== */
:deep(.detail-dialog .el-dialog) { border-radius: 20px; overflow: hidden; }
:deep(.detail-dialog .el-dialog__header) { padding: 0; margin: 0; border-bottom: none; }
:deep(.detail-dialog .el-dialog__body) { padding: 0; }
:deep(.detail-dialog .el-dialog__footer) { padding: 0 24px 20px; border-top: none; }
.dialog-header {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 20px 24px;
  border-bottom: 1px solid #f1f5f9;
}
.dialog-header-icon { width: 40px; height: 40px; flex-shrink: 0; }
.dialog-header-icon svg { width: 100%; height: 100%; }
.dialog-title { font-size: 16px; font-weight: 700; color: #0f172a; margin: 0 0 2px; }
.dialog-subtitle { font-size: 12px; color: #94a3b8; margin: 0; }
.detail-layout { display: flex; }
.detail-img { width: 260px; flex-shrink: 0; background: #f8fafc; display: flex; align-items: center; justify-content: center; }
.dim { width: 260px; height: 260px; border-radius: 0; }
.dim-ph { width: 260px; height: 260px; display: flex; align-items: center; justify-content: center; }
.detail-content { flex: 1; padding: 20px 24px; display: flex; flex-direction: column; gap: 14px; }
.detail-section { display: flex; gap: 12px; }
.ds-icon {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  margin-top: 2px;
}
.ds-icon.symptom { background: rgba(239,68,68,0.1); color: #ef4444; }
.ds-icon.cause { background: rgba(245,158,11,0.1); color: #f59e0b; }
.ds-icon.prevent { background: rgba(16,185,129,0.1); color: #10b981; }
.ds-icon svg { width: 16px; height: 16px; }
.ds-title { font-size: 13px; font-weight: 700; color: #374151; margin: 0 0 6px; }
.ds-text { font-size: 14px; color: #475569; line-height: 1.7; margin: 0; }
.detail-section.prevent {
  background: rgba(16,185,129,0.05);
  border: 1px solid rgba(16,185,129,0.12);
  border-radius: 10px;
  padding: 12px 14px;
}
.detail-section.prevent .ds-title { color: #047857; }
.btn-dlg-secondary { border: 1.5px solid #e2e8f0 !important; color: #64748b !important; border-radius: 10px; font-weight: 600; }

/* ===== 编辑弹窗 ===== */
:deep(.edit-dialog .el-dialog) { border-radius: 20px; }
:deep(.edit-dialog .el-dialog__header) { padding: 20px 24px 0; margin: 0; }
:deep(.edit-dialog .el-dialog__body) { padding: 16px 24px 24px; }
:deep(.edit-dialog .el-dialog__footer) { padding: 0 24px 20px; border-top: none; }
.btn-submit {
  background: linear-gradient(135deg, #10b981, #059669) !important;
  border: none !important;
  border-radius: 10px;
  font-weight: 600;
  color: white !important;
}
</style>
