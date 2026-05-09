<template>
  <div class="fields-page">
    <!-- Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <path d="M24 8L8 18v20l16 6 16-6V18L24 8z" fill="rgba(255,255,255,0.15)" stroke="white" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M24 16v12M18 22l6 6 6-6" stroke="white" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">地块管理</h1>
          <p class="hero-sub">管理您的农田地块，记录种植信息与土壤状况</p>
        </div>
        <div class="hero-actions">
          <el-button class="btn-outline" @click="generateFields">导入示例地块</el-button>
          <el-button class="add-btn" @click="showForm = true">
            <svg viewBox="0 0 20 20" fill="currentColor" width="15" height="15">
              <path fill-rule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clip-rule="evenodd"/>
            </svg>
            添加地块
          </el-button>
        </div>
      </div>
    </div>

    <!-- 主体玻璃卡片 -->
    <div class="glass-card main-card" v-loading="loading">
      <div v-if="fields.length === 0 && !loading" class="empty-state">
        <div class="empty-animation">
          <svg viewBox="0 0 120 100" fill="none" class="empty-svg">
            <circle cx="60" cy="50" r="45" fill="rgba(16,185,129,0.05)" stroke="rgba(16,185,129,0.12)" stroke-width="1.5" stroke-dasharray="5 3"/>
            <path d="M60 20L35 35v30l25 10 25-10V35L60 20z" fill="rgba(16,185,129,0.06)" stroke="rgba(16,185,129,0.2)" stroke-width="1.5" stroke-dasharray="4 3" stroke-linejoin="round"/>
            <path d="M60 35v15M50 45l10 10 10-10" stroke="#10b981" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </div>
        <h3 class="empty-title">暂无地块数据</h3>
        <p class="empty-desc">添加您的第一个农田地块</p>
      </div>

      <div v-else class="fields-grid">
        <div v-for="(f, i) in fields" :key="f.id" class="field-card" :style="{ animationDelay: `${i * 80}ms` }">
          <div class="fc-banner" :style="{ background: getBannerColor(i) }">
            <div class="fc-icon">
              <svg viewBox="0 0 32 32" fill="none" width="32" height="32">
                <path d="M16 4L4 12v16l12 8 12-8V12L16 4z" fill="rgba(255,255,255,0.2)" stroke="rgba(255,255,255,0.4)" stroke-width="1.5"/>
              </svg>
            </div>
            <span class="fc-name">{{ f.field_name }}</span>
          </div>
          <div class="fc-body">
            <div class="fc-row"><span class="fcr-k">作物</span><span class="fcr-v crop">{{ f.crop_name || '—' }}</span></div>
            <div class="fc-row"><span class="fcr-k">面积</span><span class="fcr-v">{{ f.area ? f.area + ' 亩' : '—' }}</span></div>
            <div class="fc-row"><span class="fcr-k">位置</span><span class="fcr-v">{{ f.location || '—' }}</span></div>
            <div class="fc-row"><span class="fcr-k">土壤</span><span class="fcr-v">{{ f.soil_type || '—' }}</span></div>
            <p v-if="f.description" class="fc-desc">{{ f.description }}</p>
            <div class="fc-actions">
              <button class="btn-edit" @click="editField(f)">
                <svg viewBox="0 0 16 16" fill="currentColor" width="13" height="13">
                  <path d="M11.013 1.22a1.75 1.75 0 012.474 0l1.086 1.086a1.75 1.75 0 010 2.474l-8.61 8.61c-.21.21-.47.364-.756.445l-3.251.93a.75.75 0 01-.927-.928l.929-3.25c.081-.286.235-.547.445-.758l8.61-8.61zm1.414 1.06l-8.61 8.61a.75.75 0 00-.22.53l.93 3.25c.014.099.037.196.07.292l-.001 1.999a1.75 1.75 0 01-.508.984l-1.086 1.086a1.75 1.75 0 01-2.474-2.474l1.086-1.086a.75.75 0 01.984-.508l3.25.93c.096.033.193.056.292.07l2 0a1.75 1.75 0 00.53-.22l8.61-8.61z"/>
                </svg>
                编辑
              </button>
              <button class="btn-del" @click="handleDelete(f.id)">
                <svg viewBox="0 0 16 16" fill="currentColor" width="13" height="13">
                  <path d="M5.5 5.5A.5.5 0 016 6v6a.5.5 0 01-1 0V6a.5.5 0 01.5-.5zm2.5 0a.5.5 0 01.5.5v6a.5.5 0 01-1 0V6a.5.5 0 01.5-.5zm3 .5a.5.5 0 00-1 0v6a.5.5 0 001 0V6z"/>
                  <path fill-rule="evenodd" d="M14.5 3a1 1 0 01-1 1H13v9a2 2 0 01-2 2H5a2 2 0 01-2-2V4h-.5a1 1 0 01-1-1V2a1 1 0 011-1H6a1 1 0 011-1h2a1 1 0 011 1h3.5a1 1 0 011 1v1zM4.118 4L4 4.059V13a1 1 0 001 1h6a1 1 0 001-1V4.059L11.882 4H4.118zM2.5 3V2h9v1h-9z"/>
                </svg>
                删除
              </button>
            </div>
          </div>
        </div>
      </div>

      <div v-if="pagination.total > 0" class="pagination-row">
        <span class="pagination-info">共 <strong>{{ pagination.total }}</strong> 块地块</span>
        <el-pagination
          v-model:current-page="pagination.page"
          v-model:page-size="pagination.page_size"
          :total="pagination.total"
          :page-sizes="[12, 24, 36]"
          layout="sizes, prev, pager, next"
          @size-change="handleSizeChange"
          @current-change="handlePageChange"
        />
      </div>
    </div>

    <!-- 弹窗 -->
    <el-dialog v-model="showForm" :title="editingField ? '编辑地块' : '添加地块'" width="500px" class="field-dialog">
      <el-form :model="form" label-position="top" class="field-form">
        <el-form-item label="地块名称" required><el-input v-model="form.field_name" placeholder="如：一号温室大棚" /></el-form-item>
        <el-form-item label="当前作物"><el-input v-model="form.crop_name" placeholder="如：番茄、黄瓜" /></el-form-item>
        <div class="form-row">
          <el-form-item label="面积（亩）"><el-input-number v-model="form.area" :min="0" :precision="2" style="width:100%" /></el-form-item>
          <el-form-item label="土壤类型"><el-select v-model="form.soil_type" clearable style="width:100%"><el-option label="壤土" value="壤土" /><el-option label="沙质土" value="沙质土" /><el-option label="黏土" value="黏土" /><el-option label="沙壤土" value="沙壤土" /></el-select></el-form-item>
        </div>
        <el-form-item label="位置"><el-input v-model="form.location" placeholder="如：村东头，大棚A区" /></el-form-item>
        <el-form-item label="备注"><el-input v-model="form.description" type="textarea" :rows="3" placeholder="地块特点、备注信息" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showForm = false">取消</el-button>
        <el-button type="primary" class="btn-submit" @click="handleSave">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { fieldApi, type FieldItem } from '@/api/field'

const loading = ref(false)
const fields = ref<FieldItem[]>([])
const showForm = ref(false)
const editingField = ref<FieldItem | null>(null)
const form = reactive({ field_name: '', crop_name: '', area: undefined as number | undefined, location: '', soil_type: '', description: '' })
const pagination = reactive({ page: 1, page_size: 12, total: 0 })

const BANNER_COLORS = [
  'linear-gradient(135deg, #064e3b, #047857)',
  'linear-gradient(135deg, #1e3a5f, #1d4ed8)',
  'linear-gradient(135deg, #3b1f5f, #7c3aed)',
  'linear-gradient(135deg, #5f1f1f, #dc2626)',
  'linear-gradient(135deg, #1f3f1f, #16a34a)',
]

function getBannerColor(i: number) { return BANNER_COLORS[i % BANNER_COLORS.length] }

async function fetchFields() {
  loading.value = true
  try {
    const res = await fieldApi.getList({ page: pagination.page, page_size: pagination.page_size })
    fields.value = res.items
    pagination.total = res.total
  } catch { ElMessage.error('获取地块失败') }
  finally { loading.value = false }
}

function editField(f: FieldItem) {
  editingField.value = f
  Object.assign(form, { field_name: f.field_name, crop_name: f.crop_name || '', area: f.area || undefined, location: f.location || '', soil_type: f.soil_type || '', description: f.description || '' })
  showForm.value = true
}

async function handleSave() {
  if (!form.field_name) { ElMessage.warning('请输入地块名称'); return }
  try {
    if (editingField.value) { await fieldApi.update(editingField.value.id, form as any); ElMessage.success('更新成功') }
    else { await fieldApi.create(form as any); ElMessage.success('添加成功') }
    showForm.value = false
    editingField.value = null
    Object.assign(form, { field_name: '', crop_name: '', area: undefined, location: '', soil_type: '', description: '' })
    pagination.page = 1
    fetchFields()
  } catch { ElMessage.error('操作失败') }
}

async function handleDelete(id: number) {
  try { await fieldApi.delete(id); ElMessage.success('删除成功'); fetchFields() } catch { ElMessage.error('删除失败') }
}

async function generateFields() {
  try { const res = await fieldApi.generate(); ElMessage.success(res.message); pagination.page = 1; fetchFields() } catch { ElMessage.error('生成失败') }
}

function handleSizeChange() {
  pagination.page = 1
  fetchFields()
}

function handlePageChange() {
  fetchFields()
}

onMounted(() => { fetchFields() })
</script>

<style scoped>
.fields-page { display: flex; flex-direction: column; gap: 20px; padding-bottom: 32px; }

/* ===== Hero ===== */
.hero-section { position: relative; border-radius: 20px; overflow: hidden; background: linear-gradient(135deg, #064e3b 0%, #047857 50%, #059669 100%); }
.hero-bg { position: absolute; inset: 0; background: radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%), radial-gradient(ellipse at 20% 80%, rgba(16,185,129,0.3) 0%, transparent 50%); }
.hero-content { position: relative; z-index: 1; padding: 20px 24px; display: flex; align-items: center; gap: 16px; }
.hero-icon { flex-shrink: 0; width: 48px; height: 48px; }
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; }
.hero-title { font-size: 20px; font-weight: 800; color: white; margin: 0 0 3px; }
.hero-sub { font-size: 13px; color: rgba(255,255,255,0.65); margin: 0; }
.hero-actions { display: flex; gap: 10px; }
.add-btn, .btn-outline {
  height: 38px; border-radius: 10px; font-weight: 600; font-size: 13px;
  display: flex; align-items: center; gap: 6px;
}
.add-btn { background: rgba(255,255,255,0.15) !important; border: 1px solid rgba(255,255,255,0.25) !important; color: white !important; backdrop-filter: blur(4px); transition: all 0.2s; }
.add-btn:hover { background: rgba(255,255,255,0.25) !important; }
.btn-outline { background: transparent !important; border: 1px solid rgba(255,255,255,0.25) !important; color: rgba(255,255,255,0.8) !important; transition: all 0.2s; }
.btn-outline:hover { background: rgba(255,255,255,0.1) !important; }

/* ===== 玻璃卡片 ===== */
.glass-card { background: white; border-radius: 20px; border: 1px solid rgba(241,245,249,0.8); box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04); overflow: hidden; }
.main-card { padding: 0; position: relative; }

/* ===== 地块网格 ===== */
.fields-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; padding: 20px; }
.field-card {
  background: white; border-radius: 16px; border: 1px solid #f1f5f9;
  overflow: hidden; opacity: 0; animation: cardIn 0.4s ease-out forwards;
  transition: all 0.3s; box-shadow: 0 1px 3px rgba(0,0,0,0.04);
}
@keyframes cardIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
.field-card:hover { transform: translateY(-3px); box-shadow: 0 12px 28px rgba(0,0,0,0.08); }

.fc-banner { padding: 16px; display: flex; align-items: center; gap: 10px; }
.fc-icon { flex-shrink: 0; }
.fc-name { font-size: 15px; font-weight: 700; color: white; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.fc-body { padding: 14px; }
.fc-row { display: flex; align-items: center; gap: 8px; margin-bottom: 8px; }
.fcr-k { font-size: 12px; color: #94a3b8; min-width: 36px; }
.fcr-v { font-size: 13px; font-weight: 500; color: #1e293b; }
.fcr-v.crop { color: #059669; font-weight: 600; }
.fc-desc { font-size: 12px; color: #64748b; margin: 0 0 10px; line-height: 1.5; }
.fc-actions { display: flex; gap: 8px; border-top: 1px solid #f1f5f9; padding-top: 10px; margin-top: 4px; }
.btn-edit, .btn-del {
  flex: 1; display: flex; align-items: center; justify-content: center; gap: 5px;
  font-size: 12px; font-weight: 600; padding: 6px 10px;
  border-radius: 8px; border: 1px solid; background: transparent;
  cursor: pointer; transition: all 0.2s;
}
.btn-edit { color: #6366f1; border-color: rgba(99,102,241,0.3); }
.btn-edit:hover { background: rgba(99,102,241,0.05); }
.btn-del { color: #ef4444; border-color: rgba(239,68,68,0.3); }
.btn-del:hover { background: rgba(239,68,68,0.05); }

/* ===== 空状态 ===== */
.empty-state { display: flex; flex-direction: column; align-items: center; text-align: center; padding: 80px 32px; }
.empty-animation { width: 120px; height: 100px; margin-bottom: 20px; }
.empty-svg { width: 100%; height: 100%; }
.empty-title { font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 8px; }
.empty-desc { font-size: 14px; color: #94a3b8; margin: 0; }

/* ===== 分页 ===== */
.pagination-row { display: flex; align-items: center; justify-content: space-between; padding: 16px 20px; border-top: 1px solid #f1f5f9; }
.pagination-info { font-size: 13px; color: #64748b; }
.pagination-info strong { color: #1e293b; font-weight: 700; }

/* ===== 弹窗 ===== */
:deep(.field-dialog .el-dialog) { border-radius: 20px; }
:deep(.field-dialog .el-dialog__header) { padding: 20px 24px 0; margin: 0; }
:deep(.field-dialog .el-dialog__body) { padding: 16px 24px 24px; }
:deep(.field-dialog .el-dialog__footer) { padding: 0 24px 20px; border-top: none; }
.field-form { }
.form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.btn-submit { background: linear-gradient(135deg, #10b981, #059669) !important; border: none !important; border-radius: 10px; font-weight: 600; color: white !important; }
</style>
